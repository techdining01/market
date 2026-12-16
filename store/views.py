from django.shortcuts import render, get_object_or_404
from .models import Product
from category.models import Category
from carts.models import CartItem, Cart
from carts.views import _cart_id
from django.core.paginator import Paginator
from django.http import response
from django.db.models import Q


def store(request, product_slug=None):
    if product_slug:
        category = get_object_or_404(Category, slug=product_slug)
        products = Product.objects.filter(category=category, is_available=True)
        paginator = Paginator(products, 2)
        page_number = request.GET.get("page")
        page_obj = paginator.get_page(page_number)
        products_count = products.count()
    else:
        products = Product.objects.all().filter(is_available=True)
        paginator = Paginator(products, 2)
        page_number = request.GET.get("page")
        page_obj = paginator.get_page(page_number)
        products_count = products.count()

    context = {"products": page_obj, "products_count": products_count}

    return render(request, "store/store.html", context)


def product_detail(request, category_slug, product_slug):
    try:
        product = Product.objects.get(category__slug=category_slug, slug=product_slug)
        in_cart = CartItem.objects.filter(
            cart__cart_id=_cart_id(request), product=product
        ).exists()

    except Exception:
        raise response.Http404

    print(product)

    context = {"product": product, "in_cart": in_cart}
    return render(request, "store/product_detail.html", context)


def search(request):
    context = {}
    if "keyword" in request.GET:
        keyword = request.GET['keyword']
        if keyword:
            products = Product.objects.filter(Q(name__icontains=keyword) | Q(description__icontains=keyword))
            products_count = products.count()
            paginator = Paginator(products, 2)
            page_number = request.GET.get("page")
            page_obj = paginator.get_page(page_number)

            con = {"products": page_obj, "products_count": products_count}
            context.update(con)
    return render(request, "store/store.html", context)
