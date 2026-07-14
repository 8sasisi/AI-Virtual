from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('processing', '0001_initial'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.AlterField(
            model_name='generationtask',
            name='created_at',
            field=models.DateTimeField(auto_now_add=True, db_index=True),
        ),
        migrations.AlterField(
            model_name='generationtask',
            name='status',
            field=models.CharField(choices=[('pending', 'Pending'), ('processing', 'Processing'), ('completed', 'Completed'), ('failed', 'Failed')], db_index=True, default='pending', max_length=20),
        ),
        migrations.AddIndex(
            model_name='generationtask',
            index=models.Index(fields=['status', '-created_at'], name='processing__status_3c7efc_idx'),
        ),
        migrations.AddIndex(
            model_name='generationtask',
            index=models.Index(fields=['user', '-created_at'], name='processing__user_id_d2c476_idx'),
        ),
    ]
