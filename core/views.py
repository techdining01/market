from django.shortcuts import render
from store.models import Product
from django.http import JsonResponse, HttpResponse
from django.db.models import Q


def home(request):
    products = Product.objects.all()

    context = {
        "products": products,
    }
    return render(request, "home.html", context)


# def search(request):
#     query = request.GET.get("q", "")

#     products = Product.objects.filter(
#         Q(name__icontains=query) | Q(description__icontains=query)
#     )

#     result = [
#         {"name": p.name, "description": p.description, "price": p.price}
#         for p in products
#     ]
    
#     return JsonResponse({"result": result})
