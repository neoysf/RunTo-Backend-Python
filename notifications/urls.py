from django.urls import path
from .views import MyNotificationsView, NotificationDetailView

urlpatterns = [
    path('', MyNotificationsView.as_view(), name='notifications'),
    path('<int:pk>/', NotificationDetailView.as_view(), name='notification-detail'),
]