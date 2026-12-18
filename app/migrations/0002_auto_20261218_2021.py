from tortoise import migrations
from tortoise.migrations import operations as ops
from tortoise import fields

class Migration(migrations.Migration):
    dependencies = [('models', '0001_init')]

    initial = False

    operations = [
        ops.AlterField(
            model_name='User',
            name='last_login',
            field=fields.DatetimeField(auto_now=False, auto_now_add=False),
        ),
    ]
