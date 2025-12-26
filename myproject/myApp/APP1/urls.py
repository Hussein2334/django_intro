from django.urls import path
from . import views
from django.contrib.auth import views as auth_views 

urlpatterns = [
    path('', views.home, name='home'),
    path('about_us', views.about, name='about'),
    path('announcement', views.announcement, name='announcement'),
    path('courses', views.courses, name='courses'),
    path('herroes', views.herroes, name='herroes'),
    path('application', views.application, name='application'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
]
