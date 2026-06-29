"""
python manage.py seed_data

Fills the DB with demo categories and products for Электрон store.
"""
from django.core.management.base import BaseCommand
from apps.catalog.models import Category, Product, ProductCharacteristic, CharacteristicGroup
from apps.pages.models import SiteInfo


class Command(BaseCommand):
    help = 'Seed demo data for Электрон store'

    def handle(self, *args, **options):
        self.stdout.write('Seeding categories...')

        # Root categories (matches the Электрон store profile)
        cats = {}

        def make_cat(name, parent=None, icon='', order=0):
            obj, _ = Category.objects.get_or_create(name=name, defaults={'parent': parent, 'icon': icon, 'order': order})
            return obj

        cats['appliances'] = make_cat('Бытовая техника', icon='🏠', order=1)
        cats['electronics'] = make_cat('Электроника', icon='📱', order=2)
        cats['tools'] = make_cat('Инструмент и стройка', icon='🔧', order=3)
        cats['moto'] = make_cat('Мототехника', icon='🏍', order=4)
        cats['garden'] = make_cat('Садовая техника', icon='🌿', order=5)
        cats['outdoor'] = make_cat('Активный отдых и туризм', icon='⛺', order=6)

        # Appliances subcats
        cats['built_in'] = make_cat('Встраиваемая техника', parent=cats['appliances'], order=1)
        cats['kitchen'] = make_cat('Техника для кухни', parent=cats['appliances'], order=2)
        cats['home_tech'] = make_cat('Техника для дома', parent=cats['appliances'], order=3)

        # Built-in subcats
        cats['cooktops'] = make_cat('Варочные панели', parent=cats['built_in'], order=1)
        cats['ovens'] = make_cat('Духовые шкафы', parent=cats['built_in'], order=2)
        cats['hoods'] = make_cat('Вытяжки', parent=cats['built_in'], order=3)
        cats['dishwashers'] = make_cat('Встраиваемые посудомоечные машины', parent=cats['built_in'], order=4)

        # Cooktop subcats
        cats['elec_cooktops'] = make_cat('Варочные панели электрические', parent=cats['cooktops'], order=1)
        cats['induction'] = make_cat('Варочные панели индукционные', parent=cats['cooktops'], order=2)
        cats['gas_cooktops'] = make_cat('Варочные панели газовые', parent=cats['cooktops'], order=3)

        # Kitchen
        cats['fridges'] = make_cat('Холодильники', parent=cats['appliances'], order=5)
        cats['washers'] = make_cat('Стиральные машины', parent=cats['home_tech'], order=1)
        cats['tvs'] = make_cat('Телевизоры', parent=cats['electronics'], order=1)
        cats['phones'] = make_cat('Смартфоны', parent=cats['electronics'], order=2)

        # Electronics tools
        cats['drills'] = make_cat('Сверлильные инструменты', parent=cats['tools'], order=1)
        cats['bits'] = make_cat('Наборы бит', parent=cats['drills'], order=1)

        self.stdout.write('Seeding products...')

        # Char groups
        group_general, _ = CharacteristicGroup.objects.get_or_create(
            name='Общие параметры', category=cats['elec_cooktops'], defaults={'order': 1}
        )
        group_burners, _ = CharacteristicGroup.objects.get_or_create(
            name='Конфорки', category=cats['elec_cooktops'], defaults={'order': 2}
        )

        # DEXP induction cooktop (as seen in screenshots)
        p1, created = Product.objects.get_or_create(
            name='Индукционная варочная поверхность DEXP EH-I4MB/B',
            defaults={
                'article': '5059780',
                'category': cats['elec_cooktops'],
                'brand': 'DEXP',
                'description': 'Индукционная варочная поверхность DEXP EH-I4MB/B поддерживает режим программируемого таймера. '
                               'Она приостанавливает работу прибора по достижении обозначенного пользователем временного интервала. '
                               'Однозначная технология автоматически определяет наличие или отсутствие посуды, а после нагрева конкретной области. '
                               'Сенсорная панель открывает доступ к параметрам, в том числе функции блокировки. '
                               'Активировав опцию «Пауза», хозяйки смогут возобновить кулинарный процесс с выбранными ранее настройками.',
                'price': 7699,
                'old_price': 8999,
                'in_stock': True,
                'stock_count': 22,
                'is_hit': True,
                'is_active': True,
            }
        )
        if created:
            ProductCharacteristic.objects.bulk_create([
                ProductCharacteristic(product=p1, group=group_general, name='Тип', value='индукционная варочная поверхность', order=1),
                ProductCharacteristic(product=p1, group=group_general, name='Основной цвет', value='чёрный', order=2),
                ProductCharacteristic(product=p1, group=group_general, name='Установка', value='независимая', order=3),
                ProductCharacteristic(product=p1, group=group_general, name='Основной материал', value='стеклокерамика', order=4),
                ProductCharacteristic(product=p1, group=group_general, name='Габариты', value='59 × 52 × 6.2 см', order=5),
                ProductCharacteristic(product=p1, group=group_burners, name='Всего конфорок', value='4 шт', order=1),
                ProductCharacteristic(product=p1, group=group_burners, name='Число экспресс-конфорок', value='4 шт', order=2),
                ProductCharacteristic(product=p1, group=group_burners, name='Размеры конфорок', value='160 мм, 180 мм, 210 мм', order=3),
                ProductCharacteristic(product=p1, group=group_burners, name='Минимальный диаметр посуды', value='120 мм', order=4),
            ])

        # DEXP 2-burner induction
        p2, created = Product.objects.get_or_create(
            name='Индукционная варочная поверхность DEXP EH-I2MB/B',
            defaults={
                'article': '5059781',
                'category': cats['elec_cooktops'],
                'brand': 'DEXP',
                'description': 'Компактная индукционная панель на 2 конфорки. Хит продаж.',
                'price': 4799,
                'in_stock': True,
                'stock_count': 20,
                'is_hit': True,
                'is_active': True,
            }
        )

        # Electric cooktop
        p3, created = Product.objects.get_or_create(
            name='Электрическая варочная поверхность DEXP CH-30L',
            defaults={
                'article': '5059782',
                'category': cats['elec_cooktops'],
                'brand': 'DEXP',
                'description': 'Стеклокерамическая панель с 1 конфоркой и зоной нагрева с расширением.',
                'price': 3699,
                'in_stock': True,
                'stock_count': 29,
                'is_active': True,
            }
        )

        # Finepower bit set (as seen in screenshots)
        grp_bits, _ = CharacteristicGroup.objects.get_or_create(
            name='Основные характеристики', category=cats['bits'], defaults={'order': 1}
        )
        p4, created = Product.objects.get_or_create(
            name='Набор бит Finepower FPTR45',
            defaults={
                'article': '5466249',
                'category': cats['bits'],
                'brand': 'Finepower',
                'description': 'Набор бит Finepower FPTR45 предназначен для оснащения винтовертов, дрелей-шуруповертов и шуруповертов. '
                               'Комплект состоит из 45 предметов, в том числе торцевых головок 6, 8, 10 мм. '
                               'Набор Finepower FPTR45 включает в себя биты T10, T15, T20, T25, T27, T30, T40, SL3, SL4, SL5, SL6, PH1, PH2, PH3, PZ1, PZ2, PZ3.',
                'price': 1199,
                'in_stock': True,
                'stock_count': 18,
                'is_featured': True,
                'is_active': True,
            }
        )
        if created:
            ProductCharacteristic.objects.bulk_create([
                ProductCharacteristic(product=p4, group=grp_bits, name='Биты', value='1/4"', order=1),
                ProductCharacteristic(product=p4, group=grp_bits, name='Головки', value='1/4": 6 мм, 10 мм, 8 мм', order=2),
                ProductCharacteristic(product=p4, group=grp_bits, name='Предметов в наборе', value='45 шт', order=3),
                ProductCharacteristic(product=p4, group=grp_bits, name='Материал', value='сталь S2', order=4),
                ProductCharacteristic(product=p4, group=grp_bits, name='Типы бит', value='T10, T15, T20, T25, T27, T30, T40, SL, PH, PZ', order=5),
            ])

        # Smartphone
        p5, _ = Product.objects.get_or_create(
            name='Смартфон Samsung Galaxy Tab S10 FE+ Wi-Fi 256 Гб',
            defaults={
                'category': cats['phones'],
                'brand': 'Samsung',
                'price': 49999,
                'in_stock': True,
                'stock_count': 5,
                'is_new': True,
                'is_active': True,
            }
        )

        # Site info
        SiteInfo.objects.get_or_create(
            site_name='Электрон',
            defaults={
                'city': 'Белореченск',
                'phone': '8-800-000-00-00',
                'address': 'г. Белореченск, ул. Ленина, 1',
                'email': 'info@electron-shop.ru',
                'working_hours': 'Пн–Вс: 09:00–21:00',
                'footer_text': '© 2025 Электрон. Магазин бытовой техники, электроники и инструмента.',
            }
        )

        self.stdout.write(self.style.SUCCESS('✅ Demo data seeded successfully!'))
