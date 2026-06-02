from django.urls import path
from .views import VerificationRequestView

urlpatterns = [
    path('', VerificationRequestView.as_view(), name='verification'),
]