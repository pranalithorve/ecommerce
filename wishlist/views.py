from django.shortcuts import render, redirect
from .models import Wishlist
from django.contrib import messages
from catalog.models import Product


def wishlist_list_view(request):
    wishlist = Wishlist.objects.filter(user=request.user)
    print("wishlist>>>>", wishlist)
    return render(request, "wishlist/wishlist.html", {"wishlist":[w for w in wishlist]})


def wishlist_add(request, product_id):
    # product= Product.objects.filter(id=product_id).order_by("-created")  # order history
    if request.method == 'POST':
        # product_id = request.POST.get('product_id')
        print("product_id>>>>>>>, ",product_id)
        productRes = Product.objects.filter(id=product_id)
        product = [p for p in productRes]
        validateUniquenessOfProductsInList(request, product, product_id)
        wishlist= Wishlist.objects.create(
            user=request.user,
            product=product[0]
        )
        messages.success(request, "✅ Product added to your wishlist!")
    return redirect(request.META.get('HTTP_REFERER', '/'))


def validateUniquenessOfProductsInList(request, products, product_id):
        products = Wishlist.objects.filter(user=request.user, product__in=products)
        if len(products)>0:
            messages.error(request, f"{product_id} is already present in wishlist!")
            raise Exception(f"{product_id} is already present in wishlist!")


def wishlist_remove(request, product_id):
    # product= Product.objects.filter(id=product_id).order_by("-created")  # order history
    if request.method == 'POST':
        productRes = Product.objects.filter(id=product_id)
        product = [p for p in productRes]
        wishlist_product = Wishlist.objects.filter(user=request.user, product__in=product)
        wishlist_product.delete()
        messages.success(request, "✅ Product removed from your wishlist!")  
    return redirect(request.META.get('HTTP_REFERER', '/'))
