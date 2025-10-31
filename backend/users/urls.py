from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, RegisterView, ProfileView

router = DefaultRouter()
router.register(r'', UserViewSet, basename='user')

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('profile/', ProfileView.as_view(), name='profile'),
] + router.urls
