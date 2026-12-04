from django.urls import path
from .views import CartView, CartItemDetailView

urlpatterns = [
    path('cart/', CartView.as_view(), name='cart'),
    path('cart/<int:pk>/', CartItemDetailView.as_view(), name='cart-item-detail'),
]