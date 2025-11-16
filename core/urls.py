from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    RegisterView, JobViewSet,
    ApplyView, MyApplicationsView
)

router = DefaultRouter()
router.register(r'jobs', JobViewSet, basename='job')

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('apply/', ApplyView.as_view(), name='apply-job'),
    path('myapplications/', MyApplicationsView.as_view(), name='my-applications'),
]

urlpatterns += router.urls
