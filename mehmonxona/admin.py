from django.contrib import admin
from .models import *
# Register your models here.
admin.site.register([room_size, room_type, rooms, employee, users, deal])