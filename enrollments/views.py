from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import Enrollment, LectureProgress
from .serializers import EnrollmentSerializer, LectureProgressSerializer
from courses.models import Course

class EnrollView(generics.CreateAPIView):
    serializer_class = EnrollmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(student=self.request.user)

class ProgressUpdateView(generics.UpdateAPIView):
    queryset = LectureProgress.objects.all()
    serializer_class = LectureProgressSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        enrollment_id = self.request.data.get('enrollment')
        lecture_id = self.request.data.get('lecture')
        obj, created = LectureProgress.objects.get_or_create(
            enrollment_id=enrollment_id,
            lecture_id=lecture_id
        )
        return obj
