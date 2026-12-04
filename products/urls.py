from django.urls import path
from .views import CategoryListView, ProductListView, ProductDetailView, SeedCatalogView

urlpatterns = [
    path('categories/', CategoryListView.as_view(), name='category-list'),
    path('products/', ProductListView.as_view(), name='product-list'),
    path('products/seed/', SeedCatalogView.as_view(), name='product-seed'),
    path('products/<slug:slug>/', ProductDetailView.as_view(), name='product-detail'),
]