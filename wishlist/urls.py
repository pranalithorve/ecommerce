from django.urls import path
from . import views
app_name='wishlist'
urlpatterns=[
    path('',views.wishlist_list_view, name='wishlist_list_view'),
    path('add/<int:product_id>',views.wishlist_add, name='add_to_wishlist'),
    path('remove/<int:product_id>',views.wishlist_remove, name='remove_from_wishlist'),

]
