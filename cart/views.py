from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from catalog.models import Product
from .cart import Cart
from .forms import CartAddProductForm

@require_POST
def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id, available=True)
    form = CartAddProductForm(request.POST)
    print("cart befr.........",cart, form.is_valid(), form.cleaned_data)
    if form.is_valid():
        
        cd = form.cleaned_data
        print("form.........",cd)
        cart.add(product, quantity=cd['quantity'], override=cd['override'])
        print("cart aftr.........",cart)
    return redirect("cart:cart_detail")


def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    return redirect('cart:cart_detail')

def cart_detail(request):
    cart = Cart(request)
    for item in cart:
        item['update_qty_form'] = CartAddProductForm(
            initial={'quantity': item['quantity'], 'override':True}
        )
    return render(request, 'cart/detail.html', {'cart': cart})
