from django.contrib import admin
from .models import CustomUser, LoginLog
from django.contrib.auth.admin import UserAdmin


class CustomUserAdmin(UserAdmin):
    list_display = (
        "username",
        "email",
        "first_name",
        "last_name",
        "phone_number",
        "is_staff",
        "is_active",
        "ip_address",
        
    )

    list_filter = (
        "is_staff",
        "is_superuser",
        "is_active",
        
    )

    fieldsets = (
        ("Authentication", {"fields": ("username", "email", "password")}),
        ("Personal Info", {"fields": ("first_name", "last_name", "phone_number")}),
        (
            "Permissions",
            {
                "fields": (
                    "is_staff",
                    "is_active",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                )
            },
        ),
    )

readonly_fields = ("last_login", "ip_address")


class LoginLogAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "email",
        "ip_address",
        "timestamp",
        "success",
        
    )
    readonly_fields = (
        "ip_address",
        "timestamp",
        "success",
    )


admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(LoginLog, LoginLogAdmin)
