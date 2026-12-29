from rest_framework.exceptions import NotAuthenticated
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView

from .models import PostModel
from .serializers import PostSerializer


class PostListCreateView(ListCreateAPIView):
    queryset = PostModel.objects.select_related('author').all()
    serializer_class = PostSerializer

    def perform_create(self, serializer):
        if not self.request.user or not self.request.user.is_authenticated:
            raise NotAuthenticated("user is logged out or not authenticated.please login.")
        serializer.save(author=self.request.user)


class PostRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = PostModel.objects.select_related('author').all()
    serializer_class = PostSerializer
