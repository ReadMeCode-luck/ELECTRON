from django.contrib import admin
from .models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['author_name', 'product', 'rating', 'is_approved', 'created_at']
    list_filter = ['is_approved', 'rating', 'created_at']
    list_editable = ['is_approved']
    search_fields = ['author_name', 'comment', 'product__name']
    readonly_fields = ['created_at']
    fieldsets = (
        ('Основное', {
            'fields': ('product', 'author_name', 'author_email', 'rating', 'usage_period')
        }),
        ('Суб-оценки', {
            'fields': ('rating_quality', 'rating_appearance', 'rating_ease', 'rating_value'),
            'classes': ('collapse',)
        }),
        ('Текст', {
            'fields': ('advantages', 'disadvantages', 'comment')
        }),
        ('Статус', {
            'fields': ('is_approved', 'is_with_photo', 'created_at')
        }),
    )
