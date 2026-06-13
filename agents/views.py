from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import Group, Permission
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import AgentApplicationForm
from .models import Agent, AgentApplication


# Create your views here.
def agents_list(request):
    return render(request, "agents/agents.html")


def ensure_agent_group():
    group, _ = Group.objects.get_or_create(name="Agents")
    permissions = Permission.objects.filter(
        codename__in=[
            "can_add_property",
            "can_edit_property",
            "can_delete_property",
        ]
    )
    group.permissions.set(permissions)
    return group


@login_required
def apply_to_become_agent(request):
    if hasattr(request.user, "agent"):
        messages.info(request, "You are already an approved agent.")
        return redirect("agents:agents_list")

    existing_application = AgentApplication.objects.filter(user=request.user).first()
    if existing_application and existing_application.status == AgentApplication.STATUS_PENDING:
        messages.info(request, "Your application is already pending review.")
        return redirect("main:home")

    if request.method == "POST":
        form = AgentApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.user = request.user
            application.save()
            messages.success(request, "Your application has been submitted for review.")
            return redirect("main:home")
    else:
        form = AgentApplicationForm()

    return render(request, "agents/apply_agent.html", {"form": form})


def superuser_required(view_func):
    return user_passes_test(lambda u: u.is_superuser)(view_func)


@superuser_required
def application_review_list(request):
    applications = AgentApplication.objects.select_related("user", "reviewed_by").order_by(
        "status",
        "-created_at",
    )
    return render(
        request,
        "agents/application_review_list.html",
        {"applications": applications},
    )


@superuser_required
def approve_application(request, pk):
    if request.method != "POST":
        raise PermissionDenied

    application = get_object_or_404(AgentApplication, pk=pk)

    if application.status == AgentApplication.STATUS_APPROVED:
        messages.info(request, "This application is already approved.")
        return redirect("agents:application_review_list")

    group = ensure_agent_group()
    Agent.objects.get_or_create(user=application.user)
    application.user.groups.add(group)

    application.status = AgentApplication.STATUS_APPROVED
    application.reviewed_by = request.user
    application.reviewed_at = timezone.now()
    application.save()

    messages.success(request, f"{application.full_name} has been approved as an agent.")
    return redirect("agents:application_review_list")


@superuser_required
def reject_application(request, pk):
    if request.method != "POST":
        raise PermissionDenied

    application = get_object_or_404(AgentApplication, pk=pk)

    if application.status == AgentApplication.STATUS_REJECTED:
        messages.info(request, "This application is already rejected.")
        return redirect("agents:application_review_list")

    application.status = AgentApplication.STATUS_REJECTED
    application.reviewed_by = request.user
    application.reviewed_at = timezone.now()
    application.save()

    messages.success(request, f"{application.full_name}'s application has been rejected.")
    return redirect("agents:application_review_list")