from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login
from .forms import UserForm


def signup(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Your Account creation was successful.")
            return redirect("main:home")
    else:
        form = UserForm()
    return render(request, "accounts/signup.html", {"form":form})