from rest_framework import serializers
from .models import User
from django.contrib.auth.password_validation import validate_password
from django.db.models import Avg

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'password',
            'role',
            'phone',
            'location',
            'bio',
        ]

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            role=validated_data.get('role', 'client'),
            phone=validated_data.get('phone', ''),
            location=validated_data.get('location', ''),
            bio=validated_data.get('bio', ''),
        )

        return user

class UserSerializer(serializers.ModelSerializer):
    average_rating = serializers.SerializerMethodField()
    total_reviews = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'role',
            'phone',
            'location',
            'bio',
            'profile_image',
            'average_rating',
            'total_reviews',
            'skills',
            'badges',
            'is_verified',
        ]
        read_only_fields = [
            'id',
            'username',
            'role',
            'badges',
            'is_verified',
            'average_rating',
            'total_reviews',
        ]

    def get_average_rating(self, obj):
        avg = obj.received_reviews.aggregate(avg=Avg('rating'))['avg']
        return round(avg, 1) if avg else 0

    def get_total_reviews(self, obj):
        return obj.received_reviews.count()