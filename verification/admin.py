from django.contrib import admin
from django.utils import timezone
from .models import VerificationRequest


@admin.register(VerificationRequest)
class VerificationRequestAdmin(admin.ModelAdmin):
    list_display = ['user', 'status', 'created_at', 'reviewed_at']
    list_filter = ['status']
    search_fields = ['user__username', 'user__email']

    def save_model(self, request, obj, form, change):
        if obj.status in ['approved', 'rejected'] and not obj.reviewed_at:
            obj.reviewed_at = timezone.now()

        super().save_model(request, obj, form, change)

        if obj.status == 'approved':
            obj.user.is_verified = True

            if 'Verified' not in obj.user.badges:
                obj.user.badges.append('Verified')

            obj.user.save()