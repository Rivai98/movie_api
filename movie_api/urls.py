from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from reviews import urls as reviews_urls

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(reviews_urls)),
]
