from django.urls import path
from .views import OrderListCreateView, DashboardAnalyticsView, OrderStatusUpdateView

urlpatterns = [
    path('orders/', OrderListCreateView.as_view(), name='orders'),
    path('orders/<int:pk>/status/', OrderStatusUpdateView.as_view(), name='order-status'),
    path('dashboard/analytics/', DashboardAnalyticsView.as_view(), name='dashboard-analytics'),
]