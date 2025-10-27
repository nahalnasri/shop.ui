from django.db.models.expressions import result
from django.shortcuts import render

from product.models import Product


#لیست پروداکت و اطلاعاتی که میخوایم رو به باید یه hom.html ارسال کنیم
# Create your views here.
def home(request):
    products=Product.objects.all()
    result=list(products.values('id','name', 'slug'))
    return render(request, 'home.html',{'products':products})