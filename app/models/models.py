from datetime import datetime

from tortoise import fields
from tortoise.models import Model

class User(Model):
    id            = fields.IntField(primary_key=True)
    is_active     = fields.BooleanField()
    is_admin      = fields.BooleanField()
    gh_login      = fields.CharField(max_length=64)
    gh_node_id    = fields.CharField(max_length=64)
    gh_avatar_url = fields.CharField(max_length=64)
    gh_type       = fields.CharField(max_length=64)
    gh_created_at = fields.DateTimeField(auto_now_add=True)
    creation_date = fields.DateTimeField(auto_now_add=True)
    last_login    = fields.DateTimeField(auto_now_add=True)


class UserNote(Model):
    id            = fields.IntField(primary_key=True)
    user_id       = fields.IntField()
    note_added_by = fields.IntField(default=None, foreign_key="user.id")
    note          = fields.CharField(max_length=140)
    created_at    = fields.DateTimeField(auto_now_add=True)
