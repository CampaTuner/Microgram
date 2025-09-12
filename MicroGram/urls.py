
from django.contrib import admin
from django.urls import path, include
from . import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.Home, name='home'),
    path('posts/', views.Posts, name='posts'),
    path('saved/', views.Saved, name='saved'),
    path('accounts/',include('accounts.urls'), name="accounts" )
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
