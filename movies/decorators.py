from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages
from django.urls import reverse


def admin_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, "Please log in first.")
            return redirect(f"{reverse('accounts:login_view')}?next={request.path}")

        if not request.user.is_staff:
            messages.error(request, "Only admins can make changes.")
            return redirect("main:home_view")

        return view_func(request, *args, **kwargs)

    return wrapper