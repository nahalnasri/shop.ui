# from django.db import models
# from django.conf import settings
# from django.utils import timezone
# from django.utils.text import slugify
#
# class Category(models.Model):
#     name = models.CharField(max_length=50, unique=True, verbose_name="نام دسته‌بندی")
#     slug = models.SlugField(max_length=50, unique=True, allow_unicode=True)
#
#     class Meta:
#         verbose_name = "دسته‌بندی"
#         verbose_name_plural = "دسته‌بندی‌ها"
#
#     def __str__(self):
#         return self.name
#
#     def save(self, *args, **kwargs):
#         if not self.slug:
#             self.slug = slugify(self.name, allow_unicode=True)
#         super().save(*args, **kwargs)
#
# class Article(models.Model):
#     title = models.CharField(max_length=200, verbose_name="عنوان مقاله")
#     content = models.TextField(verbose_name="محتوا")
#     publish_date = models.DateTimeField(default=timezone.now, verbose_name="تاریخ انتشار")
#     category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
#     view_count = models.PositiveIntegerField(default=0, verbose_name="تعداد بازدید")
#
#     class Meta:
#         verbose_name = "مقاله"
#         verbose_name_plural = "مقالات"
#         ordering = ['-publish_date']
#
#     def __str__(self):
#         return self.title


# # articles/models.py
# from django.db import models
# from django.conf import settings
# from django.utils import timezone
# from django.utils.text import slugify
#
# class Category(models.Model):
#     id = models.AutoField(primary_key=True)
#     name = models.CharField(max_length=50, unique=True, verbose_name="نام دسته‌بندی")
#     slug = models.SlugField(max_length=50, unique=True, allow_unicode=True)
#     title = models.CharField(max_length=200)
#     class Meta:
#         verbose_name = "دسته‌بندی"
#         verbose_name_plural = "دسته‌بندی‌ها"
#
#     def __str__(self):
#         return self.title
#
#     def save(self, *args, **kwargs):
#         if not self.slug:
#             self.slug = slugify(self.name, allow_unicode=True)
#         super().save(*args, **kwargs)
#
# class Article(models.Model):
#     title = models.CharField(max_length=200, verbose_name="عنوان مقاله")
#     content = models.TextField(verbose_name="محتوا")
#     publish_date = models.DateTimeField(default=timezone.now, verbose_name="تاریخ انتشار")
#     category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
#     view_count = models.PositiveIntegerField(default=0, verbose_name="تعداد بازدید")
#
#     class Meta:
#         verbose_name = "مقاله"
#         verbose_name_plural = "مقالات"
#         ordering = ['-publish_date']
#
#     def __str__(self):
#         return self.titlefrom django.db import models


from django.conf import settings
from django.db import models
from django.utils import timezone
from django.utils.text import slugify

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="نام دسته‌بندی")
    slug = models.SlugField(unique=True, blank=True, verbose_name="اسلاگ")

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class Article(models.Model):
    title = models.CharField(max_length=200, verbose_name="عنوان")
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True ,  verbose_name="نویسنده")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="دسته‌بندی")
    image = models.ImageField(upload_to='articles/',null=True, verbose_name="تصویر")
    summary = models.TextField(verbose_name="خلاصه")
    content = models.TextField(verbose_name="محتوا")
    publish_date = models.DateTimeField(default=timezone.now, verbose_name="تاریخ انتشار")
    reading_time = models.PositiveIntegerField(verbose_name="زمان مطالعه (دقیقه)")
    view_count = models.PositiveIntegerField(default=0, verbose_name="تعداد بازدید")
    slug = models.SlugField(unique=True, blank=True, verbose_name="اسلاگ")

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title