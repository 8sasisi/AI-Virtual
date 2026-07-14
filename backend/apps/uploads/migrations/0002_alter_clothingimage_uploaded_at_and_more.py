from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('uploads', '0001_initial'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.AlterField(
            model_name='clothingimage',
            name='uploaded_at',
            field=models.DateTimeField(auto_now_add=True, db_index=True),
        ),
        migrations.AlterField(
            model_name='modelimage',
            name='uploaded_at',
            field=models.DateTimeField(auto_now_add=True, db_index=True),
        ),
        migrations.AddIndex(
            model_name='clothingimage',
            index=models.Index(fields=['user', '-uploaded_at'], name='uploads_clo_user_id_b4739a_idx'),
        ),
        migrations.AddIndex(
            model_name='modelimage',
            index=models.Index(fields=['user', '-uploaded_at'], name='uploads_mod_user_id_d08613_idx'),
        ),
    ]
