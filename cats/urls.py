from django.urls import path, include
from rest_framework.routers import SimpleRouter
from .views import CatViewSet

router = SimpleRouter()
router.register(r'', CatViewSet, basename='cats')

urlpatterns = [
    path('', include(router.urls)),
]