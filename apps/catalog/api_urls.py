from django.urls import path
from .views import product_search_api

urlpatterns = [
    path('search/', product_search_api, name='product_search_api'),
]
