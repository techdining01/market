from django.contrib import admin
from .models import Payment, Order, OrderProduct


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ["user", "payment_id", "payment_method", "amount_paid"]
    list_filter = ["user", "payment_id", "payment_method", "amount_paid"]


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = [
        "user",
        "payment",
        "order_number",
        "first_name",
        "last_name",
        "phone",
        "email",
        "address_line_1",
        "address_line_2",
        "country",
        "state",
        "city",
        "order_note",
        "order_total",
        "tax",
        "status",
        "ip",
        "is_ordered",
    ]

    list_filter = [
        "user",
        "payment",
        "first_name",
        "phone",
        "order_number",
        "is_ordered",
    ]
