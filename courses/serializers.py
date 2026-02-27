from rest_framework import serializers
from .models import Category, Course, Module, Lecture
from django.contrib.auth import get_user_model

User = get_user_model()

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class LectureSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lecture
        fields = ('id', 'title', 'content', 'video_url', 'order')

class ModuleSerializer(serializers.ModelSerializer):
    lectures = LectureSerializer(many=True, read_only=True)
    class Meta:
        model = Module
        fields = ('id', 'title', 'order', 'lectures')

class CourseSerializer(serializers.ModelSerializer):
    instructor_name = serializers.ReadOnlyField(source='instructor.full_name')
    category_name = serializers.ReadOnlyField(source='category.name')
    modules = ModuleSerializer(many=True, read_only=True)
    
    class Meta:
        model = Course
        fields = ('id', 'title', 'description', 'instructor', 'instructor_name', 
                  'category', 'category_name', 'price', 'thumbnail', 
                  'is_published', 'created_at', 'modules')
        read_only_fields = ('instructor',)

class CourseListSerializer(serializers.ModelSerializer):
    instructor_name = serializers.ReadOnlyField(source='instructor.full_name')
    category_name = serializers.ReadOnlyField(source='category.name')
    
    class Meta:
        model = Course
        fields = ('id', 'title', 'instructor_name', 'category_name', 'price', 'thumbnail', 'is_published')
