from rest_framework import serializers
from .models import Product, Category


class ProductSearchSerializer(serializers.ModelSerializer):
    url = serializers.SerializerMethodField()
    category_name = serializers.SerializerMethodField()
    image_url = serializers.SerializerMethodField()
    brand = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = ['id', 'name', 'price', 'brand', 'category_name', 'url', 'image_url']

    def get_url(self, obj):
        return obj.get_absolute_url()

    def get_category_name(self, obj):
        return obj.category.name if obj.category else ''

    def get_image_url(self, obj):
        if obj.main_image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.main_image.url)
        return ''

    def get_brand(self, obj):
        return obj.brand.name if obj.brand else ''


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug']
