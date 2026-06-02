from django.db import models
from django.conf import settings
from jobs.models import Job


class Payment(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('held', 'Held in Escrow'),
        ('released', 'Released'),
        ('refunded', 'Refunded'),
        ('failed', 'Failed'),
    )

    job = models.OneToOneField(Job, on_delete=models.CASCADE, related_name='payment')

    payer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='payments_made'
    )

    receiver = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='payments_received'
    )

    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.amount} AZN - {self.status}"