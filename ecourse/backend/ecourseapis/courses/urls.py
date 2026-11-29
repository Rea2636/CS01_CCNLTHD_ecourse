from unittest.mock import DEFAULT

from django.contrib import admin
from rest_framework.routers import DefaultRouter

from courses import views
from django.urls import path, include, re_path
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

from courses.admin import admin_site

r = DefaultRouter()
r.register('category', views.CategoryViewSet)
r.register('course', views.CourseViewSet)

schema_view = get_schema_view(
    openapi.Info(
        title="Course API",
        default_version='v1',
        description="APIs for CourseApp",
        contact=openapi.Contact(email="laviloc26052006@gmail.com"),
        license=openapi.License(name="La Vĩ Lộc@2026"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('', include(r.urls)),
    path('admin/', admin_site.urls),

    re_path(r'^swagger(?P<format>\.json|\.yaml)$',schema_view.without_ui(cache_timeout=0),
        name='schema-json'),
    re_path(r'^swagger/$',schema_view.with_ui('swagger', cache_timeout=0),
        name = 'schema-swagger-ui'),
    re_path(r'^redoc/$',schema_view.with_ui('redoc', cache_timeout=0),
        name='schema-redoc')
]
