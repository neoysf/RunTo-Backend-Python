from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import VerificationRequest
from .serializers import VerificationRequestSerializer


class VerificationRequestView(generics.ListCreateAPIView):
    serializer_class = VerificationRequestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return VerificationRequest.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)