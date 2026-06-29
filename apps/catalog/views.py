import json
from django.shortcuts import render, get_object_or_404
from django.db.models import Q, Avg, Count
from django.core.paginator import Paginator
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Brand, BrandBanner, Category, Product, ProductCharacteristic
from .serializers import ProductSearchSerializer

RECENTLY_VIEWED_COOKIE = 'recently_viewed'
RECENTLY_VIEWED_MAX = 10


def _get_recently_viewed(request):
    """Return list of recently viewed Products from cookie."""
    raw = request.COOKIES.get(RECENTLY_VIEWED_COOKIE, '[]')
    try:
        ids = json.loads(raw)
    except Exception:
        ids = []
    if not ids:
        return []
    products = {p.id: p for p in Product.objects.filter(id__in=ids, is_active=True).select_related('category')}
    return [products[pid] for pid in ids if pid in products]


def _set_recently_viewed(response, request, product):
    """Add product id to recently viewed cookie."""
    raw = request.COOKIES.get(RECENTLY_VIEWED_COOKIE, '[]')
    try:
        ids = json.loads(raw)
    except Exception:
        ids = []
    pid = product.id
    if pid in ids:
        ids.remove(pid)
    ids.insert(0, pid)
    ids = ids[:RECENTLY_VIEWED_MAX]
    response.set_cookie(RECENTLY_VIEWED_COOKIE, json.dumps(ids), max_age=60*60*24*30, samesite='Lax')
    return response


def catalog_home(request):
    root_categories = Category.objects.filter(parent=None, is_active=True).order_by('order', 'name')
    return render(request, 'catalog/catalog_home.html', {'root_categories': root_categories})


def category_view(request, slug):
    category = get_object_or_404(Category, slug=slug, is_active=True)
    children = category.children.filter(is_active=True).order_by('order', 'name')

    # Collect all descendant category ids
    def get_all_ids(cat):
        ids = [cat.id]
        for child in cat.children.filter(is_active=True):
            ids.extend(get_all_ids(child))
        return ids

    all_ids = get_all_ids(category)

    products = Product.objects.filter(
        category_id__in=all_ids, is_active=True
    ).select_related('category', 'brand')

    # Filtering
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    brand = request.GET.get('brand')
    in_stock = request.GET.get('in_stock')
    sort = request.GET.get('sort', 'popular')

    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)
    if brand:
        products = products.filter(brand__slug=brand)
    if in_stock:
        products = products.filter(in_stock=True)

    if sort == 'price_asc':
        products = products.order_by('price')
    elif sort == 'price_desc':
        products = products.order_by('-price')
    elif sort == 'new':
        products = products.order_by('-created_at')
    else:
        products = products.order_by('-is_hit', '-created_at')

    brands = Brand.objects.filter(
        products__category_id__in=all_ids,
        products__is_active=True,
    ).distinct().order_by('name')

    paginator = Paginator(products, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    ancestors = category.get_ancestors()

    sort_options = [
        ('popular', 'Популярные'),
        ('new', 'Новинки'),
        ('price_asc', 'Дешевле'),
        ('price_desc', 'Дороже'),
    ]

    context = {
        'category': category,
        'children': children,
        'page_obj': page_obj,
        'brands': brands,
        'ancestors': ancestors,
        'sort': sort,
        'sort_options': sort_options,
        'has_children': children.exists(),
    }
    return render(request, 'catalog/category.html', context)


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)
    images = list(product.product_images.all())
    if product.main_image:
        # Add main_image as first if not already in gallery
        main_urls = [img.image.url for img in images]
        if product.main_image.url not in main_urls:
            pass  # main image shown separately

    # Group characteristics
    from itertools import groupby
    chars = product.characteristics.all().select_related('group')
    grouped_chars = {}
    for char in chars:
        group_name = char.group.name if char.group else 'Общие'
        if group_name not in grouped_chars:
            grouped_chars[group_name] = []
        grouped_chars[group_name].append(char)

    # Reviews
    reviews = product.reviews.filter(is_approved=True).order_by('-created_at')
    avg_rating = reviews.aggregate(Avg('rating'))['rating__avg']

    # Related products
    related = Product.objects.filter(
        category=product.category, is_active=True
    ).exclude(id=product.id)[:8]

    # Ancestors for breadcrumb
    ancestors = product.category.get_ancestors() if product.category else []

    context = {
        'product': product,
        'images': images,
        'grouped_chars': grouped_chars,
        'reviews': reviews,
        'avg_rating': avg_rating,
        'related': related,
        'ancestors': ancestors,
        'recently_viewed': _get_recently_viewed(request),
    }
    response = render(request, 'catalog/product_detail.html', context)
    _set_recently_viewed(response, request, product)
    return response


def brand_detail(request, slug):
    brand = get_object_or_404(Brand, slug=slug, is_active=True)

    # All brand products base queryset
    brand_products = Product.objects.filter(
        brand=brand, is_active=True
    ).select_related('category', 'brand')

    # Slider banners (from admin)
    banners = brand.banners.all()

    # Featured ("Лучшие предложения") — is_featured or is_hit
    featured = brand_products.filter(is_featured=True)[:12]
    if not featured:
        featured = brand_products.filter(is_hit=True)[:12]

    # Novelties
    new_products = brand_products.filter(is_new=True)[:12]

    # Unique categories for this brand
    cat_ids = brand_products.values_list('category_id', flat=True).distinct()
    categories = Category.objects.filter(id__in=cat_ids, is_active=True).order_by('order', 'name')

    # Recent approved reviews on brand products
    from apps.reviews.models import Review
    reviews = Review.objects.filter(
        product__brand=brand,
        is_approved=True
    ).select_related('product').order_by('-created_at')[:6]

    # All products with sort/pagination
    sort = request.GET.get('sort', 'popular')
    if sort == 'price_asc':
        all_products = brand_products.order_by('price')
    elif sort == 'price_desc':
        all_products = brand_products.order_by('-price')
    elif sort == 'new':
        all_products = brand_products.order_by('-created_at')
    else:
        all_products = brand_products.order_by('-is_hit', '-created_at')

    paginator = Paginator(all_products, 12)
    page_obj = paginator.get_page(request.GET.get('page'))

    sort_options = [
        ('popular', 'Популярные'),
        ('new', 'Новинки'),
        ('price_asc', 'Дешевле'),
        ('price_desc', 'Дороже'),
    ]

    return render(request, 'catalog/brand_detail.html', {
        'brand': brand,
        'banners': banners,
        'featured': featured,
        'new_products': new_products,
        'categories': categories,
        'reviews': reviews,
        'page_obj': page_obj,
        'sort': sort,
        'sort_options': sort_options,
    })


@api_view(['GET'])
def product_search_api(request):
    query = request.GET.get('q', '').strip()
    if len(query) < 2:
        return Response([])
    products = Product.objects.filter(
        Q(name__icontains=query) | Q(brand__name__icontains=query) | Q(article__icontains=query),
        is_active=True
    ).select_related('category', 'brand')[:10]
    serializer = ProductSearchSerializer(products, many=True, context={'request': request})
    return Response(serializer.data)
