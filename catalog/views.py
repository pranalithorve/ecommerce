from django.shortcuts import render, get_object_or_404
from .models import Product, Category
from cart.forms import CartAddProductForm

def product_list(request, slug=None):
    category = None
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)
    if slug:
        category = get_object_or_404(Category, slug=slug)
        products = products.filter(category=category)
    q = request.GET.get('q')
    if q:
        products = products.filter(name__icontains=q)
    return render(request,'catalog/product_list.html',{
        'category': category, 'categories': categories,'products':products
    })

def product_detail(request,slug):
    product = get_object_or_404(Product, slug=slug, available=True)
    cart_form = CartAddProductForm()
    return render(request, 'catalog/product_detail.html', {
        'product': product, 'cart_form': cart_form
    })

def product_detail_by_id(request,product_id):
    product = get_object_or_404(Product, id=product_id, available=True)
    cart_form = CartAddProductForm()
    return render(request, 'catalog/product_detail.html', {
        'product': product, 'cart_form': cart_form
    })
