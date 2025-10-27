from multiprocessing.resource_tracker import register

from django.contrib import admin

from product.models import ContentCategory
from .models import User, Purchase, Register

# Register your models here.
admin.site.register(User)
admin.site.register(Purchase)
admin.site.register(Register)

