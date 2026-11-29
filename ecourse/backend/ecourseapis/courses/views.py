from django.contrib.admin.templatetags.admin_list import pagination
from django.http import HttpResponse
from rest_framework import viewsets, generics
from courses.models import Category, Course
from courses import serializers, paginators
from rest_framework.decorators import action


# Create your views here.
class CategoryViewSet(viewsets.ViewSet, generics.ListAPIView):
    queryset = Category.objects.filter(active=True)
    serializer_class = serializers.CategorySerializiers


class CourseViewSet(viewsets.ViewSet, generics.ListAPIView):
    queryset = Course.objects.filter(active=True)
    serializer_class = serializers.CourseSerializers
    pagination_class = paginators.CoursePaginator

    def get_queryset(self):
        query = self.queryset

        q = self.request.query_params.get('q')
        if q:
            query = query.filter(subject__icontains=q)
        category_id = self.request.query_params.get('category_id')

        if category_id:
            query = query.filter(category_id=category_id)
        return query

@action(methods=['get'], url_path='lesson',detail= True)
def get_lesson(self, request, pk):
    course = self.get_object().lesson_set_filter(active = True)