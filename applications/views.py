from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Application
from .serializers import ApplicationSerializer
from jobs.models import Job
from notifications.models import Notification

class ApplicationListCreateView(generics.ListCreateAPIView):
    serializer_class = ApplicationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Application.objects.all().order_by('-created_at')

    def perform_create(self, serializer):
        application = serializer.save(worker=self.request.user)

        Notification.objects.create(
            user=application.job.client,
            title="New application received",
            message=f"{self.request.user.username} applied to your job: {application.job.title}",
            notification_type="application"
        )


class MyApplicationsView(generics.ListAPIView):
    serializer_class = ApplicationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Application.objects.filter(worker=self.request.user).order_by('-created_at')


class JobApplicationsView(generics.ListAPIView):
    serializer_class = ApplicationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Application.objects.filter(
            job__client=self.request.user
        ).order_by('-created_at')

class ApplicationDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ApplicationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Application.objects.filter(job__client=self.request.user)

    def perform_update(self, serializer):
        application = serializer.save()

        if application.status == 'accepted':
            job = application.job
            job.status = 'assigned'
            job.save()

            Application.objects.filter(job=job).exclude(id=application.id).update(
                status='rejected'
            )

            Notification.objects.create(
                user=application.worker,
                title="Application accepted",
                message=f"Your application for {job.title} was accepted.",
                notification_type="application"
            )

        elif application.status == 'rejected':
            Notification.objects.create(
                user=application.worker,
                title="Application rejected",
                message=f"Your application for {application.job.title} was rejected.",
                notification_type="application"
            )