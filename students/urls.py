from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    StudentListView,
    StudentDetailView,
    StudentCreateView,
    StudentUpdateView,
    StudentDeleteView,
    StudentViewSet,
    EnrollmentViewSet,
    EnrollmentCreateView,
    EnrollmentUpdateView,
    EnrollmentDeleteView,
)


app_name = 'students'

router = DefaultRouter()
router.register(r'students', StudentViewSet)
router.register(r'enrollments', EnrollmentViewSet)


urlpatterns = [
    path('', StudentListView.as_view(), name='list'),
    path('create/', StudentCreateView.as_view(), name='create'),
    path('<int:pk>/', StudentDetailView.as_view(), name='detail'),
    path('<int:pk>/edit/', StudentUpdateView.as_view(), name='edit'),
    path('<int:pk>/delete/', StudentDeleteView.as_view(), name='delete'),
    path('api/', include(router.urls)),
    path('enrollments/create/', EnrollmentCreateView.as_view(), name='enrollment_create'),
    path('enrollments/<int:pk>/edit/', EnrollmentUpdateView.as_view(), name='enrollment_edit'),
    path('enrollments/<int:pk>/delete/', EnrollmentDeleteView.as_view(), name='enrollment_delete'),
]
