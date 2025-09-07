from django.contrib import admin
from .models import Orders, OrderItem, Payment

@admin.register(Orders)
class OrdersAdmin(admin.ModelAdmin):
    list_display = ('user', 'first_name', 'last_name', 'email', 'city', 'postal_code', 'paid')

@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('product', 'order', 'price', 'quantity')
    list_filter = ('order',)
    search_fields = ('order',)


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('order', 'user', 'method', 'amount','status')
    list_filter = ('order', 'method')
    search_fields = ('order',)
