from django.shortcuts import render
from django.template.loader import render_to_string
from django.http import HttpResponse, HttpResponseBadRequest, HttpResponseForbidden, HttpResponseServerError
from .models import HeroBanner, PromoBanner, SiteInfo
from apps.catalog.models import Brand, Product, Category
from apps.catalog.views import _get_recently_viewed


def home(request):
    banners = HeroBanner.objects.filter(is_active=True).order_by('order')
    promo_top = PromoBanner.objects.filter(is_active=True, position='top').order_by('order')
    promo_middle = PromoBanner.objects.filter(is_active=True, position='middle').order_by('order')

    featured = Product.objects.filter(is_active=True, is_featured=True).select_related('category')[:8]
    hits = Product.objects.filter(is_active=True, is_hit=True).select_related('category')[:8]
    new_products = Product.objects.filter(is_active=True, is_new=True).select_related('category')[:8]

    site_info = SiteInfo.get_info()
    recently_viewed = _get_recently_viewed(request)
    brands = Brand.objects.filter(is_active=True).order_by('order', 'name')

    context = {
        'banners': banners,
        'promo_top': promo_top,
        'promo_middle': promo_middle,
        'featured': featured,
        'hits': hits,
        'new_products': new_products,
        'site_info': site_info,
        'recently_viewed': recently_viewed,
        'brands': brands,
    }
    return render(request, 'home/index.html', context)


# ── Custom error handlers ─────────────────────────────────────────────────────

def e_handler400(request, exception=None):
    return HttpResponseBadRequest(render_to_string('errors/400.html'))


def e_handler403(request, exception=None):
    return HttpResponseForbidden(render_to_string('errors/403.html'))


def csrf_failure(request, reason=''):
    return HttpResponseForbidden(render_to_string('errors/403.html', {'reason': reason}))


def e_handler404(request, exception=None):
    return HttpResponse(render_to_string('errors/404.html'), status=404)


def e_handler500(request):
    return HttpResponseServerError(render_to_string('errors/500.html'))
