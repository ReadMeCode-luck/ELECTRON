from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Review(models.Model):
    product = models.ForeignKey(
        'catalog.Product', on_delete=models.CASCADE,
        related_name='reviews', verbose_name='Товар'
    )
    author_name = models.CharField('Имя', max_length=100)
    author_email = models.EmailField('Email', blank=True)
    rating = models.PositiveSmallIntegerField(
        'Общая оценка',
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    # Sub-ratings (optional)
    rating_quality = models.PositiveSmallIntegerField(
        'Качество', blank=True, null=True,
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    rating_appearance = models.PositiveSmallIntegerField(
        'Внешний вид', blank=True, null=True,
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    rating_ease = models.PositiveSmallIntegerField(
        'Простота использования', blank=True, null=True,
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    rating_value = models.PositiveSmallIntegerField(
        'Цена/качество', blank=True, null=True,
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )

    usage_period = models.CharField('Срок использования', max_length=100, blank=True)
    advantages = models.TextField('Достоинства', blank=True)
    disadvantages = models.TextField('Недостатки', blank=True)
    comment = models.TextField('Комментарий')

    is_approved = models.BooleanField('Одобрен', default=False)
    is_with_photo = models.BooleanField('С фото', default=False)
    created_at = models.DateTimeField('Дата', auto_now_add=True)

    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.author_name} — {self.product.name} ({self.rating}★)'

    def get_star_range(self):
        return range(1, 6)
