
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.core.exceptions import PermissionDenied
from django.db import IntegrityError, transaction
from django.shortcuts import render, redirect
from django.views.decorators.http import (
    require_POST,
    require_http_methods,
)

from .forms import StudentRegistrationForm
from .models import User
# ==========================================
# STUDENT REGISTRATION
# ==========================================

@require_http_methods(["GET", "POST"])
def register_view(request):

    if request.user.is_authenticated:
        return redirect("accounts:dashboard")

    if request.method == "POST":

        form = StudentRegistrationForm(request.POST)

        if form.is_valid():
            try:
                with transaction.atomic():
                    form.save()
            except IntegrityError:
                form.add_error(
                    None,
                    "Username or email is already registered."
                )
            else:
                return redirect("accounts:pending")

    else:
        form = StudentRegistrationForm()

    return render(
        request,
        "pages/auth/register.html",
        {"form": form}
    )


# ==========================================
# PENDING ACCOUNT APPROVAL
# ==========================================

def pending_view(request):

    return render(
        request,
        "pages/auth/pending-approval.html"
    )


# ==========================================
# SECURE LOGIN
# ==========================================

@require_http_methods(["GET", "POST"])
def login_view(request):

    if request.user.is_authenticated:
        return redirect("accounts:dashboard")

    if request.method == "POST":

        form = AuthenticationForm(
            request=request,
            data=request.POST
        )

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            return redirect("accounts:dashboard")

    else:

        form = AuthenticationForm(request=request)

    return render(
        request,
        "pages/auth/login.html",
        {"form": form}
    )


# ==========================================
# SECURE LOGOUT
# ==========================================

@login_required
@require_POST
def logout_view(request):

    logout(request)

    return redirect("accounts:login")


# ==========================================
# ROLE-BASED DASHBOARD
# ==========================================

@login_required
def dashboard_view(request):

    user = request.user

    if not user.is_active:
        raise PermissionDenied

    if user.is_superuser:
        return redirect("admin:index")

    if user.approval_status != User.ApprovalStatus.APPROVED:
        raise PermissionDenied

    if user.role == User.Role.STUDENT:

        return render(
            request,
            "pages/student/dashboard.html",
            {"student": user}
        )

    elif user.role == User.Role.TEACHER:

        return render(
            request,
            "pages/teacher/dashboard.html",
            {"teacher": user}
        )
    

    elif user.role == User.Role.CAREGIVER:

        return render(
            request,
            "pages/caregiver/dashboard.html",
            {"caregiver": user}
        )

    raise PermissionDenied
