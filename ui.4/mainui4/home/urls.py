# user/urls.py
from django.urls import path

from home.views import HomePageView
from user import views
from user.views import UserRegister, UserRegisterVerify, UserLogin, UserEditProfile

app_name = 'home'

urlpatterns = [
    path ('', HomePageView.as_view(), name='home'),

]