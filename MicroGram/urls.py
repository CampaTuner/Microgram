
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('', views.Home, name='home'),
    path('login/', views.Login, name='login'),
    path('register/', views.Register, name='register'),
    path('profile/', views.Profile, name='profile'),
    path('posts/', views.Posts, name='posts'),
    path('saved/', views.Saved, name='saved'),
    path('settings/', views.Settings, name='settings'),
]
