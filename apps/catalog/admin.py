from django.contrib import admin
from django.utils.html import format_html
from .models import Brand, BrandBanner, Category, Product, ProductImage, ProductCharacteristic, CharacteristicGroup


class BrandBannerInline(admin.TabularInline):
    model = BrandBanner
    extra = 1
    fields = ['image', 'title', 'subtitle', 'link', 'order']


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ['logo_preview', 'name', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_display_links = ['logo_preview', 'name']
    search_fields = ['name']
    fields = ['name', 'logo', 'banner', 'description', 'website', 'order', 'is_active']
    inlines = [BrandBannerInline]

    def logo_preview(self, obj):
        if obj.logo:
            return format_html('<img src="{}" style="height:36px;object-fit:contain;" />', obj.logo.url)
        return '—'
    logo_preview.short_description = 'Лого'


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'parent', 'order', 'is_active', 'preview_image']
    list_filter = ['parent', 'is_active']
    list_editable = ['order', 'is_active']
    search_fields = ['name']
    ordering = ['order', 'name']
    fields = ['name', 'parent', 'description', 'image', 'icon', 'order', 'is_active']

    def preview_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:40px;border-radius:4px;" />', obj.image.url)
        return '—'
    preview_image.short_description = 'Фото'


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    fields = ['image', 'alt', 'order']


class ProductCharacteristicInline(admin.TabularInline):
    model = ProductCharacteristic
    extra = 3
    fields = ['group', 'name', 'value', 'order']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = [
        'preview_image', 'name', 'brand', 'category', 'price',
        'in_stock', 'is_active', 'is_hit', 'is_new', 'is_featured'
    ]
    list_display_links = ['preview_image', 'name']
    list_filter = ['category', 'brand', 'in_stock', 'is_active', 'is_hit', 'is_new', 'is_featured']
    list_editable = ['price', 'in_stock', 'is_active', 'is_hit', 'is_new', 'is_featured']
    search_fields = ['name', 'article', 'brand__name', 'description']
    inlines = [ProductImageInline, ProductCharacteristicInline]
    fieldsets = (
        ('Основное', {
            'fields': ('name', 'article', 'category', 'brand', 'description')
        }),
        ('Цена и наличие', {
            'fields': ('price', 'old_price', 'in_stock', 'stock_count')
        }),
        ('Главное изображение', {
            'fields': ('main_image',)
        }),
        ('Теги', {
            'fields': ('is_active', 'is_featured', 'is_new', 'is_hit')
        }),
    )

    def preview_image(self, obj):
        if obj.main_image:
            return format_html('<img src="{}" style="height:50px;border-radius:4px;" />', obj.main_image.url)
        return '—'
    preview_image.short_description = 'Фото'


@admin.register(CharacteristicGroup)
class CharacteristicGroupAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'order']
    list_editable = ['order']
    list_filter = ['category']


admin.site.site_header = 'Электрон — Управление магазином'
admin.site.site_title = 'Электрон'
admin.site.index_title = 'Панель управления'
