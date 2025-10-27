# django.core.checks import templates
# from django.urls import path
#
# from user import views
# from user.views import Register
# app_name = 'user'
# urlpatterns = [
#     path('register/',Register.as_view(), name='register'),
#
#     path('', views.home, name='home'),  # صفحه اصلی: http://127.0.0.1:8000/
#     path('register/', views.Register.as_view(), name='register'),  # ثبت نام: http://127.0.0.1:8000/user/register/
# ]

from django.urls import path
from user import views

urlpatterns = [
    path('register/', views.Register.as_view, name='register'),
]