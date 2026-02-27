from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions
from django.db.models import Count, Avg
from courses.models import Course
from accounts.models import User
from enrollments.models import Enrollment
from reviews.models import Review
from django.core.cache import cache

class AdminAnalyticsView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        data = {
            'total_users': User.objects.count(),
            'total_courses': Course.objects.count(),
            'total_enrollments': Enrollment.objects.count(),
            'avg_rating': Review.objects.aggregate(Avg('rating'))['rating__avg'] or 0,
        }
        return Response(data)

class TopCoursesView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        # Redis sorted set logic for top courses
        cache_key = 'top_courses'
        cached_data = cache.get(cache_key)
        if cached_data:
            return Response(cached_data)

        # Calculate top courses by enrollment count
        top_courses = Course.objects.annotate(
            enrollment_count=Count('enrollments')
        ).order_by('-enrollment_count')[:5]
        
        data = []
        for course in top_courses:
            data.append({
                'id': course.id,
                'title': course.title,
                'enrollments': course.enrollment_count
            })
        
        cache.set(cache_key, data, timeout=60*60) # 1 hour
        return Response(data)
