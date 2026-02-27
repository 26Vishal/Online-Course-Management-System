from rest_framework import serializers
from .models import Review

class ReviewSerializer(serializers.ModelSerializer):
    user_name = serializers.ReadOnlyField(source='user.full_name')
    class Meta:
        model = Review
        fields = ('id', 'course', 'user', 'user_name', 'rating', 'comment', 'created_at')
        read_only_fields = ('user',)
