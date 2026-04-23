from django.contrib import admin
from .models import Blog, Comment
from django.contrib.auth.models import Permission, User

admin.site.register(Blog)
admin.site.register(Comment)
admin.site.register(Permission)


# Register your models here.

