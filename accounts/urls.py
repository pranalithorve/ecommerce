from django.urls import path
from . import views

app_name = "accounts"

urlpatterns = [
    path("dashboard/", views.user_dashboard, name="dashboard"),
    path("orders/", views.order_history, name="order_history"),
    path("orders/<int:order_id>/", views.order_detail, name="order_detail"),
    path("profile/", views.profile_view, name="profile"),   # 👈 profile route
]
