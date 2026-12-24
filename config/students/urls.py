from rest_framework.routers import DefaultRouter
from django.urls import path

from .views import StudentViewSet, ExternalPostsView

router = DefaultRouter()

router.register('students', StudentViewSet, basename='student')

urlpatterns = [
    path('external-posts/', ExternalPostsView.as_view(), name='external-posts'),
]

urlpatterns += router.urls
