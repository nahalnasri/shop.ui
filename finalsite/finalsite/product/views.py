from django.shortcuts import render

from product.models import Product


#لیست پروداکت و اطلاعاتی که میخوایم رو به باید یه hom.html ارسال کنیم
# Create your views here.
def product(request,slug):
    product=Product.objects.get(slug=slug)
    return render(request, 'product.html', {'product':product})