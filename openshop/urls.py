from django.urls import path

from openshop import views

urlpatterns = [
    path('products/', views.ProductList.as_view(), name='products-list'),
    path('products/<uuid:pk>/', views.ProductDetail.as_view(), name='products-detail'),
]
