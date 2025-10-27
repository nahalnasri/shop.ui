# from django.contrib.auth.models import AbstractUser
# from django.db import models
#
# class CustomUser(AbstractUser):
#     phone = models.CharField(max_length=15, blank=True, null=True)
#     date_updated = models.DateTimeField(auto_now=True)
#
#     class Meta:
#         verbose_name = 'کاربر'
#         verbose_name_plural = 'کاربران'
#
#     def __str__(self):
#         return self.

from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    # فیلدهای اضافی برای کاربر
    email = models.EmailField(unique=True)  # ایمیل را منحصر به فرد می‌کنیم
    phone = models.CharField(max_length=15, blank=True, null=True)
    is_verified = models.BooleanField(default=False)  # وضعیت تایید ایمیل

    class Meta:
        verbose_name = 'کاربر'
        verbose_name_plural = 'کاربران'

    def __str__(self):
        return self.username