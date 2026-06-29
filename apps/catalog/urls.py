from django.urls import path
from . import views

app_name = 'catalog'

urlpatterns = [
    path('', views.catalog_home, name='catalog_home'),
    path('brand/<slug:slug>/', views.brand_detail, name='brand'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
    path('<slug:slug>/', views.category_view, name='category'),
]
