import product
from django.db import models

from product.models import Product


# Create your models here.
class Register(models.Model):
    user_email = models.EmailField(null=True)
    user_phone = models.CharField(unique=True,null=True)
    code=models.PositiveIntegerField()
    date_registered = models.DateTimeField(auto_now_add=True, null=True)



class User(models.Model):
    user_name = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=50)
    user_email = models.CharField(max_length=150, unique=True)
    user_phone = models.CharField(max_length=15, unique=True)
    date_joined = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.user_phone


class Purchase(models.Model):
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    purchase_date = models.DateField(auto_now=True)

    def __str__(self):
        return self.user.user_email