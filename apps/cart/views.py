import json
from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from apps.catalog.models import Product
from .cart import Cart
from apps.catalog.views import _get_recently_viewed


def cart_detail(request):
    cart = Cart(request)
    recently = _get_recently_viewed(request)
    return render(request, 'cart/cart.html', {
        'cart': cart,
        'recently_viewed': recently,
    })


@require_POST
def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id, is_active=True)
    try:
        data = json.loads(request.body)
        qty = int(data.get('qty', 1))
    except Exception:
        qty = 1
    cart.add(product, qty)
    return JsonResponse({'ok': True, 'count': len(cart)})


@require_POST
def cart_remove(request, product_id):
    cart = Cart(request)
    cart.remove(product_id)
    return JsonResponse({'ok': True, 'count': len(cart)})


@require_POST
def cart_update(request, product_id):
    cart = Cart(request)
    try:
        data = json.loads(request.body)
        qty = int(data.get('qty', 1))
    except Exception:
        qty = 1
    cart.update_qty(product_id, qty)
    total = cart.get_total()
    return JsonResponse({'ok': True, 'count': len(cart), 'total': str(total)})
