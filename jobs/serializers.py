from rest_framework import serializers
from .models import Job


class JobSerializer(serializers.ModelSerializer):
    client_username = serializers.CharField(source='client.username', read_only=True)

    class Meta:
        model = Job
        fields = '__all__'
        read_only_fields = ['client']