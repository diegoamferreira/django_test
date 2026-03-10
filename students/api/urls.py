from django.urls import path, include
from django.views.generic import TemplateView
from rest_framework.permissions import AllowAny
from rest_framework.routers import DefaultRouter
from rest_framework.schemas import get_schema_view
from rest_framework.renderers import JSONOpenAPIRenderer
from .viewsets import StudentViewSet

router = DefaultRouter()

router.register(r'students', StudentViewSet)

schema_view = get_schema_view(
    title="API - Gerenciamento de Estudantes",
    public=True,
    permission_classes=[AllowAny],
    renderer_classes=[JSONOpenAPIRenderer],
)

urlpatterns = [
    path("schema/", schema_view, name="schema"),
    path("swagger/", TemplateView.as_view(template_name="swagger-ui.html"), name="swagger"),
    path('', include(router.urls)),
]
