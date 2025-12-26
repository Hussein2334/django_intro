from django.urls import path
from . import views

urlpatterns = [
    path('another_app', views.index, name='index'),
]
