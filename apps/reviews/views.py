from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from django.views.decorators.http import require_POST
from apps.catalog.models import Product
from .models import Review


@require_POST
def add_review(request, product_slug):
    product = get_object_or_404(Product, slug=product_slug, is_active=True)
    rating = request.POST.get('rating')
    author_name = request.POST.get('author_name', '').strip()
    comment = request.POST.get('comment', '').strip()
    advantages = request.POST.get('advantages', '').strip()
    disadvantages = request.POST.get('disadvantages', '').strip()
    usage_period = request.POST.get('usage_period', '').strip()

    if not rating or not author_name or not comment:
        messages.error(request, 'Заполните все обязательные поля.')
        return redirect(product.get_absolute_url() + '#reviews')

    Review.objects.create(
        product=product,
        author_name=author_name,
        rating=int(rating),
        comment=comment,
        advantages=advantages,
        disadvantages=disadvantages,
        usage_period=usage_period,
        is_approved=False,
    )
    messages.success(request, 'Спасибо! Ваш отзыв отправлен на модерацию.')
    return redirect(product.get_absolute_url() + '#reviews')
