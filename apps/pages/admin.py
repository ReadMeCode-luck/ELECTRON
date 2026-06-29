from django.contrib import admin
from django.utils.html import format_html
from .models import HeroBanner, PromoBanner, SiteInfo


@admin.register(HeroBanner)
class HeroBannerAdmin(admin.ModelAdmin):
    list_display = ['preview', 'title', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_display_links = ['preview', 'title']

    def preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:50px;border-radius:4px;" />', obj.image.url)
        return '—'
    preview.short_description = 'Фото'


@admin.register(PromoBanner)
class PromoBannerAdmin(admin.ModelAdmin):
    list_display = ['preview', 'title', 'position', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['position', 'is_active']
    list_display_links = ['preview', 'title']

    def preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:50px;border-radius:4px;" />', obj.image.url)
        return '—'
    preview.short_description = 'Фото'


@admin.register(SiteInfo)
class SiteInfoAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Общее', {'fields': ('site_name', 'city', 'phone', 'email', 'address', 'working_hours')}),
        ('Соцсети', {'fields': ('vk_url', 'telegram_url')}),
        ('Подвал', {'fields': ('footer_text',)}),
    )

    def has_add_permission(self, request):
        return not SiteInfo.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False
