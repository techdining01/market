from django.db import models
from store.models import Product, Variation
from django.urls import reverse
from accounts.models import CustomUser


class Cart(models.Model):
    cart_id = models.CharField(max_length=64)
    updated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.cart_id


class CartItem(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, null=True)
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, null=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    variation = models.ManyToManyField(to=Variation, blank=True)
    is_active = models.BooleanField(default=True)

    def sub_total(self):
        return self.product.price * self.quantity

    def get_url(self):
        return reverse('cart')

    def __str__(self):
        return self.product.name

    