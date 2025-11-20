# forms.py

from django import forms
from django.forms import Form


class UserRegisterForm(Form):
    email = forms.EmailField(label='لطفا ایمیل خود را وارد کنید', widget=forms. TextInput)
    password = forms.CharField(label= "لطفا رمز عبور خود را وارد کنید" , widget=forms.PasswordInput)
    password2 = forms.CharField(label="رمز عبور حود را مجدد وارد نمایید", widget=forms.PasswordInput)





class UserRegisterVerifyForm(Form):
    code= forms.CharField(label='کد ایمیل شده را وارد کنید.', widget=forms.TextInput)


class UserLoginForm(forms.Form):
    email = forms.EmailField(label='لطفا ایمیل خود را وارد کنید', widget=forms.TextInput)
    password = forms.CharField(label="لطفا رمز عبور خود را وارد کنید", widget=forms.PasswordInput)



class UserEditProfileForm(forms.Form):
    name= forms.CharField(label='نام خود را وارد کنید', widget=forms.TextInput(attrs={'class':'form-control m-1'}))
    user_name=forms.CharField(label='یوزرنیم خود را وارد کنید', widget=forms.TextInput(attrs={'class':'form-control m-1'}))
    profil_image=forms.ImageField(label= 'لینک عکس خود را وارد کنید', widget=forms.TextInput(attrs={'class':'form-control m-1'}))