from .models import CartItem, Cart
from .views import _cart_id





def cart_items_count(request):
    count = 0
    if 'admin' in request.path:
        return {}
    else:
        try:
            cart = Cart.objects.filter(cart_id=_cart_id(request))
            cart_items = CartItem.objects.filter(cart=cart[:1])
            for cart_item in cart_items:
                count += cart_item.quantity
        except CartItem.DoesNotExist:
            count = 0
    return dict(count=count)
