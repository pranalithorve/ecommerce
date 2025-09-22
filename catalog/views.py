from django.shortcuts import render, get_object_or_404
from .models import Product, Category
from cart.forms import CartAddProductForm
from wishlist.models import Wishlist


def product_list(request, slug=None):
    category = None
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)
    wishlistRes = Wishlist.objects.filter(user=request.user)
    wishlist =list(map(lambda w:w.product.id, wishlistRes))
    if slug:
        category = get_object_or_404(Category, slug=slug)
        products = products.filter(category=category)
    q = request.GET.get('q')
    if q:
        products = products.filter(name__icontains=q)
    return render(request,'catalog/product_list.html',{
        'category': category, 'categories': categories,'products':products, 'wishlist': wishlist
    })

def product_detail(request,slug):
    product = get_object_or_404(Product, slug=slug, available=True)
    wishlist = False
    if product:
        wishlistRes = Wishlist.objects.filter(user=request.user, product=product)
        wishlist = True if wishlistRes else False
    cart_form = CartAddProductForm()
    return render(request, 'catalog/product_detail.html', {
        'product': product, 'cart_form': cart_form, 'wishlist': wishlist
    })

def product_detail_by_id(request,product_id):
    product = get_object_or_404(Product, id=product_id, available=True)
    wishlist = False
    if product:
        wishlistRes = Wishlist.objects.filter(user=request.user, product=product)
        wishlist = True if wishlistRes else False
    cart_form = CartAddProductForm()
    return render(request, 'catalog/product_detail.html', {
        'product': product, 'cart_form': cart_form, 'wishlist': wishlist
    })
