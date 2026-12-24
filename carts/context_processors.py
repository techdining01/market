from .models import CartItem, Cart
from .views import _cart_id





def cart_items_count(request):
    count = 0
    if 'admin' in request.path:
        return {}
    else:
        try:
            user = request.user
            if user.is_authenticated:
                cart_items = CartItem.objects.all().filter(user=user)
            else:
                cart = Cart.objects.filter(cart_id=_cart_id(request))
                cart_items = CartItem.objects.all().filter(cart=cart[:1])
            for cart_item in cart_items:
                count += cart_item.quantity
        except CartItem.DoesNotExist:
            count = 0
    return dict(count=count)
