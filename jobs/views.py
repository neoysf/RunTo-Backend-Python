from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import Job
from .serializers import JobSerializer
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q
from rest_framework.permissions import IsAuthenticated
from .permissions import IsJobOwnerOrReadOnly


class JobListCreateView(generics.ListCreateAPIView):
    serializer_class = JobSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        queryset = Job.objects.all().order_by('-created_at')

        search = self.request.query_params.get('search')
        category = self.request.query_params.get('category')
        location = self.request.query_params.get('location')

        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(description__icontains=search)
            )

        if category:
            queryset = queryset.filter(category=category)

        if location:
            queryset = queryset.filter(location__icontains=location)

        return queryset

    def perform_create(self, serializer):
        serializer.save(client=self.request.user)


class JobDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Job.objects.all()
    serializer_class = JobSerializer
    permission_classes = [IsJobOwnerOrReadOnly]


class MyJobsView(generics.ListAPIView):
    serializer_class = JobSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Job.objects.filter(client=self.request.user).order_by('-created_at')


class JobStatusUpdateView(generics.UpdateAPIView):
    queryset = Job.objects.all()
    serializer_class = JobSerializer
    permission_classes = [IsJobOwnerOrReadOnly]

    def patch(self, request, *args, **kwargs):
        job = self.get_object()
        new_status = request.data.get('status')

        allowed_statuses = ['assigned', 'in_progress', 'completed', 'cancelled']

        if new_status not in allowed_statuses:
            from rest_framework.response import Response
            return Response({'error': 'Invalid status'}, status=400)

        job.status = new_status
        job.save()

        serializer = self.get_serializer(job)
        return Response(serializer.data)