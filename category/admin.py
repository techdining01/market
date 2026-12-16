from django.contrib import admin
from .models import Category


class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}

    list_display = ("name", "slug", "description", "cat_image", "created_at")
    list_filter = ("name", "created_at")


admin.site.register(Category, CategoryAdmin)
