from django.db import models
from django.urls import reverse
from autoslug import AutoSlugField


class Brand(models.Model):
    name = models.CharField('Название бренда', max_length=200)
    slug = AutoSlugField(populate_from='name', unique=True, verbose_name='Slug')
    logo = models.ImageField('Логотип', upload_to='brands/logos/')
    banner = models.ImageField('Баннер страницы', upload_to='brands/banners/', blank=True, null=True)
    description = models.TextField('Описание', blank=True)
    website = models.URLField('Сайт', blank=True)
    order = models.PositiveIntegerField('Порядок в слайдере', default=0)
    is_active = models.BooleanField('Показывать', default=True)

    class Meta:
        verbose_name = 'Бренд'
        verbose_name_plural = 'Бренды'
        ordering = ['order', 'name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('catalog:brand', kwargs={'slug': self.slug})


class BrandBanner(models.Model):
    brand = models.ForeignKey(
        Brand, on_delete=models.CASCADE,
        related_name='banners', verbose_name='Бренд'
    )
    image = models.ImageField('Изображение баннера', upload_to='brands/banners/')
    title = models.CharField('Заголовок', max_length=200, blank=True)
    subtitle = models.CharField('Подзаголовок', max_length=300, blank=True)
    link = models.URLField('Ссылка', blank=True)
    order = models.PositiveIntegerField('Порядок', default=0)

    class Meta:
        verbose_name = 'Баннер бренда'
        verbose_name_plural = 'Баннеры бренда'
        ordering = ['order']

    def __str__(self):
        return f'Баннер {self.order} — {self.brand.name}'


class Category(models.Model):
    name = models.CharField('Название', max_length=200)
    slug = AutoSlugField(populate_from='name', unique=True, verbose_name='Slug')
    parent = models.ForeignKey(
        'self', null=True, blank=True,
        on_delete=models.SET_NULL,
        related_name='children',
        verbose_name='Родительская категория'
    )
    image = models.ImageField('Изображение', upload_to='categories/', blank=True, null=True)
    icon = models.CharField('Иконка (CSS-класс или emoji)', max_length=100, blank=True)
    description = models.TextField('Описание', blank=True)
    order = models.PositiveIntegerField('Порядок', default=0)
    is_active = models.BooleanField('Активна', default=True)

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['order', 'name']

    def __str__(self):
        # Проверяем, чтобы родитель не ссылался на ту же самую запись в БД
        if self.parent and self.parent_id != self.pk:
            return f'{self.parent.name} → {self.name}'
        return self.name

    def get_absolute_url(self):
        return reverse('catalog:category', kwargs={'slug': self.slug})

    def get_ancestors(self):
        ancestors = []
        node = self
        while node.parent:
            node = node.parent
            ancestors.insert(0, node)
        return ancestors

    def get_root(self):
        node = self
        while node.parent:
            node = node.parent
        return node


class CharacteristicGroup(models.Model):
    name = models.CharField('Название группы', max_length=200)
    order = models.PositiveIntegerField('Порядок', default=0)
    category = models.ForeignKey(
        Category, on_delete=models.CASCADE,
        related_name='char_groups',
        verbose_name='Категория'
    )

    class Meta:
        verbose_name = 'Группа характеристик'
        verbose_name_plural = 'Группы характеристик'
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField('Название', max_length=300)
    slug = AutoSlugField(populate_from='name', unique=True, verbose_name='Slug')
    article = models.CharField('Артикул', max_length=50, blank=True)
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True,
        related_name='products', verbose_name='Категория'
    )
    brand = models.ForeignKey(
        'Brand', on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='products', verbose_name='Бренд'
    )
    description = models.TextField('Описание', blank=True)
    price = models.DecimalField('Цена', max_digits=12, decimal_places=2)
    old_price = models.DecimalField('Старая цена', max_digits=12, decimal_places=2, blank=True, null=True)
    main_image = models.ImageField('Главное изображение', upload_to='products/', blank=True, null=True)
    in_stock = models.BooleanField('В наличии', default=True)
    stock_count = models.PositiveIntegerField('Кол-во на складе', default=0)
    is_active = models.BooleanField('Активен', default=True)
    is_featured = models.BooleanField('На главной', default=False)
    is_new = models.BooleanField('Новинка', default=False)
    is_hit = models.BooleanField('Хит продаж', default=False)
    created_at = models.DateTimeField('Создан', auto_now_add=True)
    updated_at = models.DateTimeField('Обновлён', auto_now=True)

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('catalog:product_detail', kwargs={'slug': self.slug})

    @property
    def discount_percent(self):
        if self.old_price and self.old_price > self.price:
            return int((1 - self.price / self.old_price) * 100)
        return None

    @property
    def rating(self):
        reviews = self.reviews.filter(is_approved=True)
        if reviews.exists():
            return round(reviews.aggregate(models.Avg('rating'))['rating__avg'], 2)
        return None

    @property
    def review_count(self):
        return self.reviews.filter(is_approved=True).count()

    def get_all_images(self):
        imgs = list(self.product_images.all())
        return imgs


class ProductImage(models.Model):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE,
        related_name='product_images', verbose_name='Товар'
    )
    image = models.ImageField('Изображение', upload_to='products/gallery/')
    alt = models.CharField('Alt текст', max_length=200, blank=True)
    order = models.PositiveIntegerField('Порядок', default=0)

    class Meta:
        verbose_name = 'Изображение товара'
        verbose_name_plural = 'Изображения товара'
        ordering = ['order']

    def __str__(self):
        return f'Фото {self.order} — {self.product.name}'


class ProductCharacteristic(models.Model):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE,
        related_name='characteristics', verbose_name='Товар'
    )
    group = models.ForeignKey(
        CharacteristicGroup, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='characteristics', verbose_name='Группа'
    )
    name = models.CharField('Характеристика', max_length=200)
    value = models.CharField('Значение', max_length=500)
    order = models.PositiveIntegerField('Порядок', default=0)

    class Meta:
        verbose_name = 'Характеристика'
        verbose_name_plural = 'Характеристики'
        ordering = ['group', 'order', 'name']

    def __str__(self):
        return f'{self.name}: {self.value}'
