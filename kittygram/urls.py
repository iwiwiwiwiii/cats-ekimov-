from django.contrib import admin
from django.urls import path, include
from rest_framework.authtoken import views 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('cats/', include('cats.urls')),
    path('api-token-auth/', views.obtain_auth_token),
    
    
    path('auth/', include('djoser.urls')),
    path('auth/', include('djoser.urls.jwt')),
]