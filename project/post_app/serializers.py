from .models import PostModel
from rest_framework import serializers


class PostSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source="author.username")
    class Meta:
        model = PostModel
        fields = ['id', "title", 'content', "author", "created_at", "updated_at"]
        read_only_fields = ['id', "author", 'created_at', 'updated_at']