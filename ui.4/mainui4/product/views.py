from django.shortcuts import render
from rest_framework.views import APIView


class ProductListView(APIView):
    def get(self,request):
        return render(request,'product/product_list.html')



class ProductDetailView(APIView):
    def get(self,request):
        return render(request, 'product/product_detail.html')