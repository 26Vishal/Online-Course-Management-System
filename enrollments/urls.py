from django.urls import path
from .views import EnrollView, ProgressUpdateView

urlpatterns = [
    path('enroll/', EnrollView.as_view(), name='enroll'),
    path('progress/', ProgressUpdateView.as_view(), name='progress-update'),
]
