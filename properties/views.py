from decimal import Decimal, InvalidOperation

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import PropertyForm, PropertyReviewForm
from .models import Property
from django.contrib.auth.views import redirect_to_login
from django.db.models import Avg, Count, Q


def property_list(request):
    query = request.GET.get("q", "").strip()

    properties = Property.objects.select_related("owner__user").order_by("-created_at")

    if query:
        search_filter = Q(title__icontains=query) | Q(description__icontains=query) | Q(address__icontains=query)

        cleaned_query = query.replace(",", "")
        try:
            price_value = Decimal(cleaned_query)
        except InvalidOperation:
            price_value = None

        if price_value is not None:
            search_filter |= Q(price=price_value)

        properties = properties.filter(search_filter).distinct()

    return render(
        request,
        "properties/properties.html",
        {
            "properties": properties,
            "query": query,
        },
    )


@login_required
def create_property(request):
    if not request.user.has_perm("agents.can_add_property"):
        raise PermissionDenied

    if request.method == "POST":
        form = PropertyForm(request.POST, request.FILES)
        if form.is_valid():
            property_item = form.save(commit=False)

            if not hasattr(request.user, "agent"):
                raise PermissionDenied("You must have an Agent profile to complete this action.")

            property_item.owner = request.user.agent
            property_item.save()

            messages.success(request, "Property created successfully.")
            return redirect("properties:property_list")
    else:
        form = PropertyForm()

    return render(request, "properties/create_property.html", {"form": form})


@login_required
def edit_property(request, pk):
    if not request.user.has_perm("agents.can_edit_property"):
        raise PermissionDenied

    property_item = get_object_or_404(Property, pk=pk)

    is_owner = hasattr(request.user, "agent") and property_item.owner_id == request.user.agent.id
    is_superuser = request.user.is_superuser

    if not (is_owner or is_superuser):
        raise PermissionDenied

    if request.method == "POST":
        form = PropertyForm(request.POST, request.FILES, instance=property_item)
        if form.is_valid():
            form.save()
            messages.success(request, "Property updated successfully.")
            return redirect("properties:property_list")
    else:
        form = PropertyForm(instance=property_item)

    return render(
        request,
        "properties/edit_property.html",
        {
            "form": form,
            "property": property_item,
        },
    )


@login_required
def delete_property(request, pk):
    if not request.user.has_perm("agents.can_delete_property"):
        raise PermissionDenied

    property_item = get_object_or_404(Property, pk=pk)

    is_owner = hasattr(request.user, "agent") and property_item.owner_id == request.user.agent.id
    is_superuser = request.user.is_superuser

    if not (is_owner or is_superuser):
        raise PermissionDenied

    if request.method == "POST":
        property_item.delete()
        messages.success(request, "Property deleted successfully.")
        return redirect("properties:property_list")

    return render(
        request,
        "properties/delete_property.html",
        {"property": property_item},
    )


def property_detail(request, pk):
    property_item = get_object_or_404(
        Property.objects.select_related("owner__user"),
        pk=pk,
    )

    reviews = property_item.reviews.select_related("user").all()

    stats = reviews.aggregate(
        average_rating=Avg("rating"),
        review_count=Count("id"),
    )

    average_rating = round(stats["average_rating"] or 0, 1)
    average_rating_stars = int(round(stats["average_rating"] or 0))
    review_count = stats["review_count"] or 0

    existing_review = None
    if request.user.is_authenticated:
        existing_review = reviews.filter(user=request.user).first()

    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect_to_login(request.path)

        form = PropertyReviewForm(request.POST, instance=existing_review)
        if form.is_valid():
            review = form.save(commit=False)
            review.property = property_item
            review.user = request.user
            review.save()
            messages.success(request, "Your review has been saved.")
            return redirect("properties:property_detail", pk=pk)
    else:
        form = PropertyReviewForm(instance=existing_review)

    return render(
        request,
        "properties/property_detail.html",
        {
            "property": property_item,
            "reviews": reviews,
            "form": form,
            "average_rating": average_rating,
            "average_rating_stars": average_rating_stars,
            "review_count": review_count,
        },
    )