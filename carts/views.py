from django.shortcuts import render, get_object_or_404, redirect
from store.models import Product, Variation
from .models import Cart, CartItem
from django.core.exceptions import ObjectDoesNotExist
from django.http.response import HttpResponse


def _cart_id(request):
    cart = request.session.session_key

    if not cart:
        cart = request.session.create()
    return cart


def add_to_cart(request, product_id):
    product = Product.objects.get(id=product_id)

    variation_list = []

    if request.method == "POST":
        for item in request.POST:
            key = item
            value = request.POST[key]

            try:
                variation = Variation.objects.get(
                    product=product,
                    variation_category__iexact=key,
                    variation_value__iexact=value,
                )
                variation_list.append(variation)
            except Exception:
                pass

    try:
        cart = Cart.objects.get(cart_id=_cart_id(request))
    except ObjectDoesNotExist:
        cart = Cart.objects.create(cart_id=_cart_id(request))
        cart.save()

    try:
        variation_list = []
        id = []
        existing_cart_item = CartItem.objects.filter(product=product, cart=cart).exists()
        if existing_cart_item:
            for item in cart_item_variation:
                cart_item_variation = existing_cart_item.variation.all()
                variation_list.append(list(item))
                id.append(item.id)


                

        cart_item.quantity += 1
        if len(variation_list) > 0:
            for item in variation_list:
                cart_item.variation.add(item)
        cart_item.save()
    except CartItem.DoesNotExist:
        cart_item = CartItem.objects.create(cart=cart, product=product, quantity=1)
        if len(variation_list) > 0:
            for item in variation_list:
                cart_item.variation.add(item)
        cart_item.save()

    return redirect("cart")


def remove_from_cart(request, product_id):
    cart = get_object_or_404(Cart, cart_id=_cart_id(request))
    product = get_object_or_404(Product, id=product_id)
    cart_item = get_object_or_404(CartItem, product=product, cart=cart)

    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()

    return redirect("cart")


def remove_cart(request, product_id):
    cart = get_object_or_404(Cart, cart_id=_cart_id(request))
    product = get_object_or_404(Product, id=product_id)
    cart_item = get_object_or_404(CartItem, cart=cart, product=product)

    cart_item.delete()

    return redirect("cart")


def cart_page(request, total=0, quantity=0, cart_items=None):
    cart = Cart.objects.get(cart_id=_cart_id(request))
    try:
        cart_items = CartItem.objects.filter(cart=cart, is_active=True)
        for cart_item in cart_items:
            total += cart_item.product.price * cart_item.quantity
            quantity += cart_item.quantity

        tax = round((2 * total) / 100, 2)

    except Cart.DoesNotExist:
        pass

    context = {
        "total": total,
        "quantity": quantity,
        "cart_items": cart_items,
        "tax": tax,
        "grand_total": total + tax,
    }
    return render(request, "store/cart.html", context)
