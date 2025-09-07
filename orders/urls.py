from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('checkout/', views.checkout, name='checkout'),
    path('confirm/', views.confirm_order, name='confirm_order'),
    path('create/', views.create_order, name='create_order'),
    path('order-created/<int:order_id>/', views.order_created, name='order_created'),
]
