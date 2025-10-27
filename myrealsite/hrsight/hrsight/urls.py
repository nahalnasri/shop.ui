# # hrsight/urls.py
# # from django.contrib import admin
# # from django.urls import path, include
# # from django.conf import settings
# # from django.conf.urls.static import static
# #
# # urlpatterns = [
# #     path('admin/', admin.site.urls),
# #     path('', include('home.urls')),
# #     path('user/', include('user.urls')),
# #     path('product/', include('product.urls')),
# # ] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
#
# from django.contrib import admin
# from django.urls import path, include
#
# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('', include('home.urls')),
#     path('articles/', include('product.urls')),
# # ]from django.contrib import admin
# from django.urls import path, include
#
# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('', include('home.urls')),
#     path('', include('user.urls')),
#     path('articles/', include('articles.urls', namespace='articles')),
# ]
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

from articles import views
from home import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('home.urls')),
    path('user/', include('user.urls')),
    path('', include('user.urls')),
    path('articles/', include('articles.urls')),
]