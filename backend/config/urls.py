
from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView


urlpatterns = [

    # 01 — HOME PAGE
    path(
        "",
        RedirectView.as_view(
            pattern_name="accounts:login",
            permanent=False
        ),
        name="home"
    ),

    # 02 — ADMINISTRATION
    path(
        "admin/",
        admin.site.urls
    ),

    # 03 — AUTHENTICATION AND STUDENT DASHBOARD
    path(
        "",
        include("apps.accounts.urls")
    ),

    # 04 — CLASS AND SUBJECTS
    path(
        "",
        include("apps.curriculum.urls")
    ),

]
