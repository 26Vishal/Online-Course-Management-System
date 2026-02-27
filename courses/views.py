from rest_framework import generics, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Course, Category, Module, Lecture
from .serializers import CourseSerializer, CourseListSerializer, CategorySerializer
from django.core.cache import cache
from rest_framework.response import Response

class IsInstructor(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role in ['INSTRUCTOR', 'ADMIN']

class CourseListView(generics.ListAPIView):
    queryset = Course.objects.filter(is_published=True)
    serializer_class = CourseListSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'instructor']
    search_fields = ['title', 'description']
    ordering_fields = ['created_at', 'price']
    permission_classes = [permissions.AllowAny]

    def list(self, request, *args, **kwargs):
        # Redis caching for course list
        cache_key = 'course_list_all'
        cached_data = cache.get(cache_key)
        if cached_data:
            return Response(cached_data)
        
        response = super().list(request, *args, **kwargs)
        cache.set(cache_key, response.data, timeout=60*15) # 15 minutes
        return response

class CourseDetailView(generics.RetrieveAPIView):
    queryset = Course.objects.filter(is_published=True)
    serializer_class = CourseSerializer
    permission_classes = [permissions.AllowAny]

class CourseCreateView(generics.CreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [IsInstructor]

    def perform_create(self, serializer):
        serializer.save(instructor=self.request.user)
        cache.delete('course_list_all') # Invalidate cache
