# # product/admin.py
# from django.contrib import admin
# from .models import Category, Article
#
# @admin.register(Category)
# class CategoryAdmin(admin.ModelAdmin):
#     list_display = ('name', 'slug')  # ایجاد شده تغییر در این خط
#     search_fields = ('name',)
#     prepopulated_fields = {'slug': ('name',)}
#
# @admin.register(Article)
# class ArticleAdmin(admin.ModelAdmin):
#     list_display = ('title', 'category', 'publish_date', 'view_count')
#     search_fields = ('title', 'content')
#     list_filter = ('category', 'publish_date')

from django.contrib import admin
from .models import Article, Category

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'category', 'publish_date', 'view_count']
    list_filter = ['category', 'publish_date']
    search_fields = ['title', 'content']
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ['view_count']

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}