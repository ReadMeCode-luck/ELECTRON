from .models import Category


def root_categories(request):
    categories = Category.objects.filter(parent=None, is_active=True).prefetch_related(
        'children'
    ).order_by('order', 'name')
    return {'root_categories': categories}
