from django.urls import path
from .views import (
    ApplicationListCreateView,
    MyApplicationsView,
    JobApplicationsView,
    ApplicationDetailView,
)

urlpatterns = [
    path('', ApplicationListCreateView.as_view(), name='applications'),
    path('my/', MyApplicationsView.as_view(), name='my-applications'),
    path('received/', JobApplicationsView.as_view(), name='received-applications'),
    path('<int:pk>/', ApplicationDetailView.as_view(), name='application-detail'),
]