"""
python manage.py setup_home_categories

Деактивирует старые корневые категории и добавляет 9 категорий для главной страницы.
"""
from django.core.management.base import BaseCommand
from apps.catalog.models import Category


CATEGORIES = [
    ('Смартфоны',          '📱'),
    ('Планшеты',           '📟'),
    ('Ноутбуки и мониторы','💻'),
    ('Гаджеты',            '🎧'),
    ('Экипировка',         '🪖'),
    ('Кондиционер',        '❄️'),
    ('Телевизоры',         '📺'),
    ('Питбайки',           '🏍'),
    ('Бытовая техника',    '🏠'),
]


class Command(BaseCommand):
    help = 'Настраивает 9 категорий для главной страницы'

    def handle(self, *args, **options):
        # Деактивируем старые корневые категории
        old = Category.objects.filter(parent=None, is_active=True)
        old_names = list(old.values_list('name', flat=True))
        if old_names:
            old.update(is_active=False)
            self.stdout.write(f'Деактивировано: {", ".join(old_names)}')

        # Создаём / обновляем нужные категории
        for order, (name, icon) in enumerate(CATEGORIES, start=1):
            obj, created = Category.objects.get_or_create(
                name=name,
                parent=None,
                defaults={'icon': icon, 'order': order, 'is_active': True},
            )
            if not created:
                obj.icon = icon
                obj.order = order
                obj.is_active = True
                obj.save()
            status = 'Создана' if created else 'Обновлена'
            self.stdout.write(f'{status}: {name} (order={order})')

        total = Category.objects.filter(parent=None, is_active=True).count()
        self.stdout.write(self.style.SUCCESS(
            f'\n✅ Готово! Активных корневых категорий: {total}'
        ))
