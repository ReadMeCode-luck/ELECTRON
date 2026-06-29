from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('catalog', '0003_brandbanner'),
    ]

    operations = [
        # Удаляем старое CharField
        migrations.RemoveField(
            model_name='product',
            name='brand',
        ),
        # Добавляем ForeignKey
        migrations.AddField(
            model_name='product',
            name='brand',
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name='products',
                to='catalog.brand',
                verbose_name='Бренд',
            ),
        ),
    ]
