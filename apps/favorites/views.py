import json
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from apps.catalog.models import Product
from apps.catalog.views import _get_recently_viewed

FAV_SESSION_KEY = 'favorites'


def get_favorites_ids(request):
    return request.session.get(FAV_SESSION_KEY, [])


def favorites_detail(request):
    ids = get_favorites_ids(request)
    products = []
    if ids:
        prod_map = {p.id: p for p in Product.objects.filter(id__in=ids, is_active=True).select_related('category')}
        products = [prod_map[pid] for pid in ids if pid in prod_map]
    total = sum(p.price for p in products)
    recently = _get_recently_viewed(request)
    return render(request, 'favorites/favorites.html', {
        'favorites': products,
        'total': total,
        'recently_viewed': recently,
    })


@require_POST
def toggle_favorite(request, product_id):
    product = get_object_or_404(Product, id=product_id, is_active=True)
    ids = get_favorites_ids(request)
    if product_id in ids:
        ids.remove(product_id)
        added = False
    else:
        ids.insert(0, product_id)
        added = True
    request.session[FAV_SESSION_KEY] = ids
    request.session.modified = True
    return JsonResponse({'ok': True, 'added': added, 'count': len(ids)})


def favorites_count(request):
    return JsonResponse({'count': len(get_favorites_ids(request))})
