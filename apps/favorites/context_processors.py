from .views import get_favorites_ids


def favorites(request):
    return {'favorites_count': len(get_favorites_ids(request))}
