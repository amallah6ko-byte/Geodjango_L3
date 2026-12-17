from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('mon_application', '0001_initial'),
    ]

    operations = [
        migrations.AlterModelOptions(
            name='categorie',
            options={'ordering': ['nom'], 'verbose_name_plural': 'Catégories'},
        ),
        migrations.AlterModelOptions(
            name='etablissement',
            options={'verbose_name_plural': 'Établissements'},
        ),
    ]
