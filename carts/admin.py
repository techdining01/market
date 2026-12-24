from django.contrib import admin
from .models import Cart, CartItem


class CartAdmin(admin.ModelAdmin):
    list_display = ("cart_id", "updated_at")


class CartItemAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "product",
        "cart",
        "quantity",
    )
    list_filter = (
        "user",
        "product",
        "quantity",
    )
    list_display_links = (
        "user",
        "product",
    )


admin.site.register(Cart, CartAdmin)
admin.site.register(CartItem, CartItemAdmin)
