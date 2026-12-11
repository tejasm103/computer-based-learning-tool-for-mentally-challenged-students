
from django.contrib import admin, messages
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    list_display = (
        "username",
        "email",
        "role",
        "approval_status",
        "is_active",
        "is_staff",
        "date_joined",
    )

    list_filter = (
        "role",
        "approval_status",
        "is_active",
        "is_staff",
        "preferred_language",
    )

    search_fields = (
        "username",
        "email",
        "first_name",
        "last_name",
    )

    ordering = ("-date_joined",)

    list_per_page = 25

    fieldsets = UserAdmin.fieldsets + (
        (
            "MindVerse Account Information",
            {
                "fields": (
                    "role",
                    "approval_status",
                    "preferred_language",
                )
            },
        ),
    )

    actions = [
        "approve_accounts",
        "reject_accounts",
        "deactivate_accounts",
    ]

    def has_module_permission(self, request):
        return request.user.is_superuser

    def has_view_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_add_permission(self, request):
        return request.user.is_superuser

    def has_change_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser

    @admin.action(description="Approve selected accounts")
    def approve_accounts(self, request, queryset):

        if not request.user.is_superuser:
            return

        count = queryset.filter(
            is_superuser=False,
            is_staff=False,
            role=User.Role.STUDENT,
        ).update(
            approval_status=User.ApprovalStatus.APPROVED,
            is_active=True,
        )

        self.message_user(
            request,
            f"{count} student account(s) approved.",
            messages.SUCCESS,
        )

    @admin.action(description="Reject selected accounts")
    def reject_accounts(self, request, queryset):

        if not request.user.is_superuser:
            return

        count = queryset.filter(
            is_superuser=False,
            is_staff=False,
            role=User.Role.STUDENT,
        ).update(
            approval_status=User.ApprovalStatus.REJECTED,
            is_active=False,
        )

        self.message_user(
            request,
            f"{count} student account(s) rejected.",
            messages.WARNING,
        )

    @admin.action(description="Deactivate selected accounts")
    def deactivate_accounts(self, request, queryset):

        if not request.user.is_superuser:
            return

        count = queryset.filter(
            is_superuser=False,
            is_staff=False,
            role=User.Role.STUDENT,
        ).update(
            is_active=False,
        )

        self.message_user(
            request,
            f"{count} student account(s) deactivated.",
            messages.WARNING,
        )


admin.site.site_header = "MindVerse Administration"
admin.site.site_title = "MindVerse Admin"
admin.site.index_title = "Inclusive Learning Lab Management"
