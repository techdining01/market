from django.contrib import admin
from .models import Product, Variation


class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "description", "stock", "price", "image", "category")
    list_display_links = ("name", "description", "price")
    list_filter = ("name", "description", "price")
    list_per_page = 10

    prepopulated_fields = {"slug": ("name",)}


class VariationAdmin(admin.ModelAdmin):
    list_display = (
        "product",
        "variation_category",
        "variation_value",
        "is_active",
        "created_at",
    )
    list_editable = ("is_active",)
    list_filter = (
        "product",
        "variation_category",
        "variation_value",
    )


admin.site.register(Product, ProductAdmin)
admin.site.register(Variation, VariationAdmin)
