from .models import PostModel
from rest_framework import serializers



class PostSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source="author.username")
    role = serializers.ReadOnlyField(source="author.role")
    class Meta:
        model = PostModel
        fields = ['id', "title", 'content', "author", "role", "created_at", "updated_at"]
        read_only_fields = ['id', "author", 'created_at', 'updated_at']



