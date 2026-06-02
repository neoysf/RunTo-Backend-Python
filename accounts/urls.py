from django.urls import path, include
from .views import RegisterView, MeView
from .views import RegisterView, MeView, UserDetailView, DashboardStatsView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('me/', MeView.as_view(), name='me'),
    path('users/<int:pk>/', UserDetailView.as_view(), name='user-detail'),
    path('dashboard/stats/', DashboardStatsView.as_view(), name='dashboard-stats'),
    path('api/chat/', include('chat.urls')),
]