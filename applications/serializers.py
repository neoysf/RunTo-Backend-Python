from rest_framework import serializers
from .models import Application


class ApplicationSerializer(serializers.ModelSerializer):
    worker_username = serializers.CharField(source='worker.username', read_only=True)

    class Meta:
        model = Application
        fields = '__all__'
        read_only_fields = ['worker']