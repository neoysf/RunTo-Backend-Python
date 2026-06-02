from django.urls import path
from .views import JobListCreateView, JobDetailView, MyJobsView, JobStatusUpdateView

urlpatterns = [
    path('', JobListCreateView.as_view(), name='jobs'),
    path('my/', MyJobsView.as_view(), name='my-jobs'),
    path('<int:pk>/', JobDetailView.as_view(), name='job-detail'),
    path('<int:pk>/status/', JobStatusUpdateView.as_view(), name='job-status-update'),
]