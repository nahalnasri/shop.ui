from django.contrib import admin

from product.models import ContentCategory, ProductContent, Product

# Register your models here.
admin.site.register(Product)
admin.site.register(ProductContent)
admin.site.register(ContentCategory)