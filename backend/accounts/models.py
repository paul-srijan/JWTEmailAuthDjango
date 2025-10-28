from django.db import models

# Create your models here.
import mongoengine as me
import datetime

class User(me.Document):
    email = me.EmailField(unique=True, required=True)
    password = me.StringField(required=True)
    bio = me.StringField(required=True)
    is_verified = me.BooleanField(default=False)
    verification_token = me.StringField()
    created_at = me.DateTimeField(default=datetime.datetime.now())

    meta = {
        'collection' : 'email_user_table',
    }

    
User.pk = property(lambda self: str(self.id))
User.get_username = lambda self: self.email