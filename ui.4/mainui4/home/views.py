from django.shortcuts import render
from rest_framework.views import APIView


class HomePageView(APIView):
    def get(self,request):
        return render(request,'home/home.html')