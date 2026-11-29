from courses.models import Category, Course
from rest_framework import serializers

class CategorySerializiers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields= '__all__'

class CourseSerializers(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'subject', 'image', 'create_date', 'category_id']