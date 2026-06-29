from django.db import models


class HeroBanner(models.Model):
    """Главный слайдер на главной странице"""
    title = models.CharField('Заголовок', max_length=200)
    subtitle = models.CharField('Подзаголовок', max_length=300, blank=True)
    button_text = models.CharField('Текст кнопки', max_length=100, blank=True, default='Подробнее')
    button_url = models.CharField('Ссылка кнопки', max_length=500, blank=True)
    image = models.ImageField('Изображение', upload_to='banners/hero/')
    background_color = models.CharField('Цвет фона (hex)', max_length=10, default='#f5f5f5')
    is_active = models.BooleanField('Активен', default=True)
    order = models.PositiveIntegerField('Порядок', default=0)

    class Meta:
        verbose_name = 'Баннер (слайдер)'
        verbose_name_plural = 'Баннеры (слайдер)'
        ordering = ['order']

    def __str__(self):
        return self.title


class PromoBanner(models.Model):
    """Рекламные карточки на главной (Как DNS)"""
    POSITION_CHOICES = [
        ('top', 'Верхний блок'),
        ('middle', 'Средний блок'),
        ('bottom', 'Нижний блок'),
    ]
    title = models.CharField('Заголовок', max_length=200)
    description = models.TextField('Описание', blank=True)
    image = models.ImageField('Изображение', upload_to='banners/promo/')
    url = models.CharField('Ссылка', max_length=500, blank=True)
    position = models.CharField('Позиция', max_length=20, choices=POSITION_CHOICES, default='top')
    badge_text = models.CharField('Бейдж (напр. НОВИНКА)', max_length=50, blank=True)
    is_active = models.BooleanField('Активен', default=True)
    order = models.PositiveIntegerField('Порядок', default=0)

    class Meta:
        verbose_name = 'Промо-баннер'
        verbose_name_plural = 'Промо-баннеры'
        ordering = ['position', 'order']

    def __str__(self):
        return self.title


class SiteInfo(models.Model):
    """Глобальные настройки сайта"""
    site_name = models.CharField('Название магазина', max_length=100, default='Электрон')
    city = models.CharField('Город', max_length=100, default='Белореченск')
    phone = models.CharField('Телефон', max_length=30, default='+7 (800) 000-00-00')
    address = models.CharField('Адрес', max_length=300, blank=True)
    email = models.EmailField('Email', blank=True)
    working_hours = models.CharField('Режим работы', max_length=200, blank=True)
    vk_url = models.URLField('ВКонтакте', blank=True)
    telegram_url = models.URLField('Telegram', blank=True)
    footer_text = models.TextField('Текст в подвале', blank=True)

    class Meta:
        verbose_name = 'Настройки сайта'
        verbose_name_plural = 'Настройки сайта'

    def __str__(self):
        return self.site_name

    @classmethod
    def get_info(cls):
        obj = cls.objects.first()
        if not obj:
            obj = cls.objects.create()
        return obj
