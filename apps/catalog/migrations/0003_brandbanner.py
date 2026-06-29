from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('catalog', '0002_brand'),
    ]

    operations = [
        migrations.CreateModel(
            name='BrandBanner',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('image', models.ImageField(upload_to='brands/banners/', verbose_name='Изображение баннера')),
                ('title', models.CharField(blank=True, max_length=200, verbose_name='Заголовок')),
                ('subtitle', models.CharField(blank=True, max_length=300, verbose_name='Подзаголовок')),
                ('link', models.URLField(blank=True, verbose_name='Ссылка')),
                ('order', models.PositiveIntegerField(default=0, verbose_name='Порядок')),
                ('brand', models.ForeignKey(
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name='banners',
                    to='catalog.brand',
                    verbose_name='Бренд',
                )),
            ],
            options={
                'verbose_name': 'Баннер бренда',
                'verbose_name_plural': 'Баннеры бренда',
                'ordering': ['order'],
            },
        ),
    ]
