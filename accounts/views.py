from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Profile
from .forms import ProfileForm
from orders.models import Orders
@login_required
def profile_view(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect("accounts:profile")
    else:
        form = ProfileForm(instance=profile)

    return render(request, "accounts/profile.html", {"form": form})

@login_required
def user_dashboard(request):
    orders = Orders.objects.filter(user=request.user).order_by("-created")  # order history
    return render(request, "accounts/dashboard.html", {"orders": orders})

@login_required
def order_history(request):
    """Show all orders for the logged-in user."""
    orders = Orders.objects.filter(user=request.user).order_by("-created")
    print("orders>>>>>>>>>>>", orders)
    return render(request, "accounts/order_history.html", {"orders": orders})




@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Orders, id=order_id, user=request.user)   

    if request.method == "POST":
        if "repeat_order" in request.POST:
            # create a new order from old items
            new_order = Orders.objects.create(
                user=request.user,
                status="pending",
                total_amount=order.total_amount,
            )
            for item in order.items.all():
                new_order.items.create(
                    product=item.product,
                    price=item.price,
                    quantity=item.quantity,
                )
            return redirect("order_detail", order_id=new_order.id)
    
    items = order.items.all()  # fetch related order items
    payments = order.payments.all()  # fetch related payment records, if any
    return render(request, "accounts/order_detail.html", {
        "order": order,
        "items": items,
        "payments": payments
    })