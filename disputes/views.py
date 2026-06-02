from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Dispute
from .serializers import DisputeSerializer


class DisputeListCreateView(generics.ListCreateAPIView):
    serializer_class = DisputeSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Dispute.objects.filter(created_by=self.request.user).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)