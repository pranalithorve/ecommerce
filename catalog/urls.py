from django.urls import path
from . import views
app_name='catalog'
urlpatterns=[
    path('',views.product_list, name='product_list'),
    path('category/<slug:slug>',views.product_list, name='product_list_by_category'),
    path('product/<slug:slug>',views.product_detail, name='product_detail'),
    path('product/id/<int:product_id>',views.product_detail_by_id, name='product_detail_by_id'),

]
