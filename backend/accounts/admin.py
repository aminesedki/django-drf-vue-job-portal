from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.translation import gettext_lazy as _
from .models import Account


@admin.register(Account)
class UserAdmin(BaseUserAdmin):
    ordering = ["id"]
    list_display = ["email", "role", "is_staff", "is_active", "created_at"]
    search_fields = ["email", "username"]
    list_filter = ["role", "is_staff", "is_active"]

    fieldsets = (
        (None, {"fields": ("email", "password")}),
        (_("Personal info"), {"fields": ("username",)}),
        (_("Role"), {"fields": ("role",)}),
        (_("Permissions"), {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
        (_("Important dates"), {"fields": ("last_login", "created_at")}),
    )

    readonly_fields = ("last_login", "created_at")

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("email", "username", "password1", "password2", "role", "is_staff", "is_superuser", "is_active"),
        }),
    )

    # Required for BaseUserAdmin when USERNAME_FIELD != username
    add_form_template = None