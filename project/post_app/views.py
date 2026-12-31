from django.contrib.auth import get_user_model
from django.db.models import Count, Q
from rest_framework import status
from rest_framework.exceptions import NotAuthenticated
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from .models import PostModel
from .permissions import IsAdminOrSuperAdmin, UserPostPermission, IsSuperAdmin
from .serializers import PostSerializer

User = get_user_model()


class PostListCreateView(ListCreateAPIView):
    queryset = PostModel.objects.select_related('author').all()
    serializer_class = PostSerializer
    permission_classes = [UserPostPermission]

    def get_queryset(self):
        qs = PostModel.objects.select_related("author").filter(is_deleted=False)
        role = getattr(self.request.user, "role", "user")
        if role == "super-admin":
            return qs
        if role == "admin":
            return qs.filter(Q(author=self.request.user) | Q(author__role__in=["user", "sub-admin"]))
        if role == "sub-admin":
            return qs.filter(Q(author=self.request.user) | Q(author__role="user"))
        return qs.filter(author=self.request.user)

    def perform_create(self, serializer):
        if not self.request.user or not self.request.user.is_authenticated:
            raise NotAuthenticated("user is logged out or not authenticated.please login.")
        serializer.save(author=self.request.user, is_deleted=False)


class PostRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = PostModel.objects.select_related('author').filter(is_deleted=False)
    serializer_class = PostSerializer
    permission_classes = [UserPostPermission]

    def perform_destroy(self, instance):
        instance.is_deleted = True
        instance.save()

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response(
            {"detail": "Post deleted successfully."},
            status=status.HTTP_200_OK,
        )


class UserPostStatsView(APIView):
    permission_classes = [IsAdminOrSuperAdmin]

    def get(self, request):
        role = getattr(request.user, "role", "user")
        users_qs = User.objects.all()

        if role == "admin":
            users_qs = users_qs.filter(Q(pk=request.user.pk) | Q(role__in=["user", "sub-admin"]))

        stats = (
            users_qs.annotate(post_count=Count("posts", filter=Q(posts__is_deleted=False)))
            .values("id", "username", "role", "post_count")
            .order_by("id")
        )
        return Response(list(stats))



class PostRestoreView(APIView):
    permission_classes = [IsSuperAdmin]

    def post(self, request, pk):
        post = get_object_or_404(PostModel, pk=pk)
        if not post.is_deleted:
            return Response({"details": "Post is already active."}, status=status.HTTP_400_BAD_REQUEST)
        post.is_deleted = False 
        post.save(update_fields=["is_deleted"])
        return Response({"detail":"Post restored successfully.", "id":post.id}, status=status.HTTP_200_OK)