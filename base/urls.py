from portfolio import settings
from . import views
from django.contrib import admin
from django.urls import path
from django.conf.urls.static import static

urlpatterns = [
    path("",views.home),
] +  static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

