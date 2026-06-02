from django.db import models
from django.conf import settings


class Job(models.Model):
    CATEGORY_CHOICES = (
        ('home_services', 'Home Services'),
        ('delivery', 'Delivery'),
        ('technical', 'Technical'),
        ('education', 'Education'),
        ('events', 'Events'),
    )

    STATUS_CHOICES = (
        ('open', 'Open'),
        ('assigned', 'Assigned'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    )

    URGENCY_CHOICES = (
        ('standard', 'Standard'),
        ('urgent', 'Urgent'),
        ('premium', 'Premium'),
    )

    title = models.CharField(max_length=255)
    description = models.TextField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    location = models.CharField(max_length=255)
    budget = models.DecimalField(max_digits=10, decimal_places=2)

    urgency = models.CharField(max_length=20, choices=URGENCY_CHOICES, default='standard')
    budget_min = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    budget_max = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    estimated_hours = models.PositiveIntegerField(blank=True, null=True)
    scheduled_start = models.DateTimeField(blank=True, null=True)
    scheduled_end = models.DateTimeField(blank=True, null=True)
    is_remote = models.BooleanField(default=False)
    views_count = models.PositiveIntegerField(default=0)

    client = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='posted_jobs'
    )

    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='open')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title



