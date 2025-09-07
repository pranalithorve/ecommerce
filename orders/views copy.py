from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Orders
from cart.cart import Cart
from decimal import Decimal

@login_required
def checkout(request):
    """Step 1: Collect checkout details (shipping + payment)."""
    cart = Cart(request)

    if request.method == 'POST':
        # Use provided email, or fallback to logged-in user email
        email = request.POST.get("email") or request.user.email
        request.session['checkout_data'] = {
            'full_name': request.POST.get('full_name'),
            'email': email,
            'address': request.POST.get('address'),
            'city': request.POST.get('city'),
            'postal_code': request.POST.get('postal_code'),
            'payment_method': request.POST.get('payment_method'),
            # "total": str(get_cart_total(cart)),  # ✅ convert Decimal to str
        }
        
        request.session.modified = True  # ensure data is saved
        return redirect('orders:confirm_order')

    return render(request, 'orders/checkout.html', {'cart': cart})


@login_required
def confirm_order(request):
    """Step 2: Show confirm page before placing order."""
    cart = Cart(request)
    checkout_data = request.session.get('checkout_data', {})
    print("request.session['checkout_data']>>>>>>",request.session['checkout_data'])
    if not checkout_data:
        return redirect('orders:checkout')

    total_amount = 0
    for item in cart:
        item['subtotal'] = item['price'] * item['quantity']
        total_amount += item['subtotal']
    print({
        'cart': cart,
        'checkout_data': checkout_data,
        'total_amount': str(total_amount)
    })
    return render(request, 'orders/confirm_order.html', {
        'cart': cart,
        'checkout_data': checkout_data,
        'total_amount': str(total_amount)
    })


@login_required
def create_order(request):
    """Step 3: Create the order on final confirmation."""
    cart = Cart(request)
    checkout_data = request.session.get('checkout_data', {})
    print("request.session['checkout_data']>>>>>>",request.session['checkout_data'])
    if request.method == 'POST' and checkout_data:
        order = Orders.objects.create(
            user=request.user,
            first_name=checkout_data.get('full_name').split(' ')[0],
            last_name=checkout_data.get('full_name').split(' ')[1] if len(checkout_data.get('full_name').split(' '))>1 else '',
            email=checkout_data.get('email'),
            address=checkout_data.get('address'),
            city=checkout_data.get('city'),
            postal_code=checkout_data.get('postal_code'),
            paid=True
        )

        for item in cart:
            print("item['price']>>>>>>>>",item['price'], "..........",type(item['price']))
            order.items.create(
                product=item['product'],
                price=Decimal(item['price']),
                quantity=item['quantity']
            )

        cart.clear()
        request.session.pop('checkout_data', None)

        return redirect('orders:order_created', order_id=order.id)

    return redirect('orders:checkout')


@login_required
def order_created(request, order_id):
    """Step get_cart_total4: Final thank you page."""
    order = get_object_or_404(Orders, id=order_id, user=request.user)
    return render(request, 'orders/order_created.html', {'order': order, 'total': order.get_total_cost()})


def get_cart_total(cart):
    """Calculate cart total as Decimal"""
    total = Decimal("0.00")
    for item in cart:  # ✅ cart is iterable (not a dict)
        total += Decimal(item["price"]) * int(item["quantity"])
    return str(total)
