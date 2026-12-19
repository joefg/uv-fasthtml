from tortoise import migrations
from tortoise.migrations import operations as ops
from tortoise import fields

class Migration(migrations.Migration):
    initial = True

    operations = [
        ops.CreateModel(
            name='User',
            fields=[
                ('id', fields.IntField(generated=True, primary_key=True, unique=True, db_index=True)),
                ('is_active', fields.BooleanField()),
                ('is_admin', fields.BooleanField()),
                ('gh_login', fields.CharField(max_length=64)),
                ('gh_node_id', fields.CharField(max_length=64)),
                ('gh_avatar_url', fields.CharField(max_length=64)),
                ('gh_type', fields.CharField(max_length=64)),
                ('gh_created_at', fields.DatetimeField(auto_now=False, auto_now_add=True)),
                ('creation_date', fields.DatetimeField(auto_now=False, auto_now_add=True)),
                ('last_login', fields.DatetimeField(auto_now=False, auto_now_add=True)),
            ],
            options={'table': 'user', 'app': 'models', 'pk_attr': 'id'},
            bases=['Model'],
        ),
        ops.CreateModel(
            name='UserNote',
            fields=[
                ('id', fields.IntField(generated=True, primary_key=True, unique=True, db_index=True)),
                ('user_id', fields.IntField()),
                ('note_added_by', fields.IntField()),
                ('note', fields.CharField(max_length=140)),
                ('created_at', fields.DatetimeField(auto_now=False, auto_now_add=True)),
            ],
            options={'table': 'usernote', 'app': 'models', 'pk_attr': 'id'},
            bases=['Model'],
        ),
    ]
