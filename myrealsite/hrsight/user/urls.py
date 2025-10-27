# # user/urls.py
# from django.urls import path
# from .views import CustomLoginView, register_view, logout_view
#
# urlpatterns = [
#     path('login/', CustomLoginView.as_view(), name='login'),
#     path('register/', register_view, name='register'),
#     path('logout/', logout_view, name='logout'),
# ]

from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('verify/<str:token>/', views.verify_email, name='verify'),
    path('profile/', views.profile_view, name='profile'),
]