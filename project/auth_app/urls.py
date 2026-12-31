from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import UserRegistrationView, UserLoginView, UserLogoutView, UserRoleUpdateView, UserListAPIView

urlpatterns = [
    path('register/', UserRegistrationView.as_view(), name='user-registration'),
    path('login/', UserLoginView.as_view(), name='user-login'),
    path('logout/', UserLogoutView.as_view(), name='user-logout'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token-refresh'),
    path("role/", UserListAPIView.as_view(), name="user-list"),
    path("role/<int:pk>/", UserRoleUpdateView.as_view(), name="user-role-update")

]