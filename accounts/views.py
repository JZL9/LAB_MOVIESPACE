from django.shortcuts import render, redirect
from django.http import HttpRequest
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.utils.http import url_has_allowed_host_and_scheme


def get_safe_next(request: HttpRequest):
    next_url = request.POST.get("next") or request.GET.get("next")
    if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
        return next_url
    return None


def signup_view(request: HttpRequest):
    if request.user.is_authenticated:
        return redirect("main:home_view")

    errors = {}
    data = {}

    if request.method == "POST":
        data = {
            "username": request.POST.get("username", "").strip(),
            "email": request.POST.get("email", "").strip(),
            "first_name": request.POST.get("first_name", "").strip(),
            "last_name": request.POST.get("last_name", "").strip(),
        }
        password = request.POST.get("password", "")
        password_confirm = request.POST.get("password_confirm", "")

        if not data["username"]:
            errors["username"] = "Username is required."
        elif User.objects.filter(username__iexact=data["username"]).exists():
            errors["username"] = "This username is already taken."

        if password != password_confirm:
            errors["password_confirm"] = "Passwords do not match."
        else:
            try:
                validate_password(password)
            except ValidationError as e:
                errors["password"] = e.messages[0]

        if not errors:
            user = User.objects.create_user(
                username=data["username"],
                email=data["email"],
                password=password,
                first_name=data["first_name"],
                last_name=data["last_name"],
            )
            login(request, user)
            messages.success(request, f"Welcome to MovieSpace, {user.username}!")
            return redirect(get_safe_next(request) or "main:home_view")

    return render(request, "accounts/signup.html", {
        "errors": errors,
        "data": data,
        "next": request.POST.get("next") or request.GET.get("next", ""),
    })


def login_view(request: HttpRequest):
    if request.user.is_authenticated:
        return redirect("main:home_view")

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            return redirect(get_safe_next(request) or "main:home_view")

        messages.error(request, "Invalid username or password.")

    return render(request, "accounts/login.html", {
        "next": request.POST.get("next") or request.GET.get("next", ""),
        "username": request.POST.get("username", ""),
    })


def logout_view(request: HttpRequest):
    if request.method == "POST":
        logout(request)
        messages.success(request, "You have been logged out.")
    return redirect("main:home_view")