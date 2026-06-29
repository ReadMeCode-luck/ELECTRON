from django.urls import path
from . import views

app_name = 'favorites'

urlpatterns = [
    path('', views.favorites_detail, name='favorites'),
    path('toggle/<int:product_id>/', views.toggle_favorite, name='toggle'),
    path('count/', views.favorites_count, name='count'),
]
