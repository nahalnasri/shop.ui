# from django.urls import path
# from . import views
#
# app_name = 'articles'  # باید با namespace یکسان باشد
#
# urlpatterns = [
#     path('', views.article_list, name='list'),  # مسیر اصلی articles/
#     path('<int:id>/', views.article_detail, name='detail'),
#     path('category/<int:category_id>/', views.article_category, name='category'),
#     path('category/<int:category_id>/', views.category_view, name='category'),
#
# ]
from django.urls import path
from . import views

app_name = 'articles'

urlpatterns = [
    path('', views.article_list, name='list'),
    path('<slug:slug>/', views.article_detail, name='detail'),
]