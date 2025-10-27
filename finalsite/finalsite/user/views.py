import random

from django.shortcuts import render, redirect
from pyexpat.errors import messages

from .forms import UserRegisterForm
from .models import Register


# Create your views here.
def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            phon=form.changed_data.get("phone")
            email=form.changed_data.get("email")
            random_code=random.randint(100000,999999)
            reg=Register(phon=phon,email=email,random_code=random_code)
            reg.save()


    elif request.method == 'GET':
        if request.user.is_authenticated:
            messages.error(request, 'شما لاگین هستید')
            return redirect('home')
        form = UserRegisterForm()
    return render(request,'register.html',context={'form':form})

def verify(request):
    return render(request,'verify.html')

def login(request):
    return render(request,'login.html')

def logout(request):
    return render(request,'logout.html')