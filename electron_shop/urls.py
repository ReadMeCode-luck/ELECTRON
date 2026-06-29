from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from apps.pages import views as pages_views

handler400 = pages_views.e_handler400
handler403 = pages_views.e_handler403
handler404 = pages_views.e_handler404
handler500 = pages_views.e_handler500

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.pages.urls')),
    path('catalog/', include('apps.catalog.urls')),
    path('reviews/', include('apps.reviews.urls')),
    path('api/', include('apps.catalog.api_urls')),
    path('users/', include('apps.users.urls')),
    path('cart/', include('apps.cart.urls')),
    path('favorites/', include('apps.favorites.urls')),
]

if settings.DEBUG:
    import debug_toolbar
    urlpatterns = [
        path('__debug__/', include(debug_toolbar.urls)),
    ] + urlpatterns
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
