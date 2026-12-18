
from django.urls import path
from .views import UserRegistrationView, AdminOnlyView

urlpatterns = [
    path('register/', UserRegistrationView.as_view(), name='register'),
    path('admin-only/', AdminOnlyView.as_view(), name='admin_only'),
]