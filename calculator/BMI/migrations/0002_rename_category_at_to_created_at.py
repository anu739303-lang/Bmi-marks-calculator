from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('BMI', '0001_initial'),
    ]

    operations = [
        migrations.RenameField(
            model_name='bmi',
            old_name='category_at',
            new_name='created_at',
        ),
    ]
