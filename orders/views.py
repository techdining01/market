from django.shortcuts import render, redirect
from .forms import OrderForm
from carts.models import Cart, CartItem
from carts.views import _cart_id


def place_order(request):
    current_user = request.user
    cart = Cart.objects.get(cart_id=_cart_id(request))
    cart_items = CartItem.objects.filter(user=current_user, cart=cart)
    
    
    return render(request, "store/place_order.html", context)
