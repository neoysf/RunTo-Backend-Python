from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import User
from .serializers import RegisterSerializer, UserSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from jobs.models import Job
from applications.models import Application
from reviews.models import Review
from payments.models import Payment

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer


class MeView(generics.RetrieveUpdateAPIView):
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user

class UserDetailView(generics.RetrieveAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class DashboardStatsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        stats = {
            "posted_jobs": Job.objects.filter(client=user).count(),
            "applications_sent": Application.objects.filter(worker=user).count(),
            "applications_received": Application.objects.filter(job__client=user).count(),
            "completed_jobs": Job.objects.filter(client=user, status='completed').count(),
            "total_reviews": Review.objects.filter(reviewed_user=user).count(),
            "payments_received": Payment.objects.filter(receiver=user).count(),
        }

        return Response(stats)