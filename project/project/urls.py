from django.contrib import admin
from django.urls import path, include
from post_app.views import PostListCreateView, PostRetrieveUpdateDestroyAPIView, UserPostStatsView, PostRestoreView

urlpatterns = [
    path('admin/', admin.site.urls),
    path("api/", include("auth_app.urls")),
    path("api-auth/", include("rest_framework.urls")),
    path("posts/", PostListCreateView.as_view(), name="post-list"),
    path("posts/<int:pk>/", PostRetrieveUpdateDestroyAPIView.as_view(), name="post-detail"),
    path("posts/stats/", UserPostStatsView.as_view(), name="post-stats"),
    path("restore/<int:pk>/", PostRestoreView.as_view(), name="post-restore"),
]