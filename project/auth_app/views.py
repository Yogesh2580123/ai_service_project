from django.shortcuts import render
from rest_framework.generics import CreateAPIView
from rest_framework.response import Response
from .serializers import UserSerializer, UserLoginSerializer, UserRoleUpdateSerializer, UserProfileSerializer
from rest_framework.views import APIView
from django.contrib.auth import authenticate
from django.urls import reverse
from rest_framework_simplejwt.tokens import RefreshToken, TokenError
from rest_framework import status
from rest_framework.generics import CreateAPIView, ListAPIView, RetrieveUpdateAPIView
from django.contrib.auth import logout
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.permissions import IsAuthenticated
from post_app.models import PostModel
from post_app.serializers import PostSerializer
from .permissions import IsSuperAdmin
from .models import User

class UserRegistrationView(CreateAPIView):
    serializer_class = UserSerializer


class UserLoginView(APIView):
    serializer_class = UserLoginSerializer


    def post(self, request):
        username = request.data.get("username")
        password=request.data.get("password")
        user = authenticate(username=username, password=password)
        if user is not None:
            refresh = RefreshToken.for_user(user)
            return Response({
                "refresh": str(refresh),
                "access": str(refresh.access_token),
                "user" : user.username,
                "role" : user.role,
                "logout_url": request.build_absolute_uri(reverse("user-logout")),
            })
        return Response({"error": "Invalid Credentials"}, status=status.HTTP_401_UNAUTHORIZED)
   


class UserLogoutView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]
    def get(self, request):
        return Response(
            {
                "details": "user logout successfully",
                "login_url": request.build_absolute_uri(reverse("user-login")),
            },
            status=status.HTTP_200_OK,
            )
    
    def post(self, request):
        refresh_token = request.data.get("refresh")
        if not refresh_token:
            return Response({"detail": "Refresh token required"}, status=status.HTTP_400_BAD_REQUEST)
        try:
            token = RefreshToken(refresh_token)
            token.blacklist()
        except TokenError:
            return Response({"detail": "Invalid or expired token"}, status=status.HTTP_400_BAD_REQUEST)
        logout(request)
        return Response(
            {
                "details": "user logout successfully",
                "login_url": request.build_absolute_uri(reverse("user-login")),
            },
            status=status.HTTP_200_OK,
        )


class UserRoleUpdateView(RetrieveUpdateAPIView):
    queryset = User.objects.all()
    serializer_class = UserRoleUpdateSerializer
    permission_classes = [IsSuperAdmin]
    http_method_names = ["get", "patch"]


class UserListAPIView(ListAPIView):
    queryset = User.objects.all().order_by("id")
    serializer_class = UserRoleUpdateSerializer
    permission_classes = [IsSuperAdmin]

class UserProfileView(RetrieveUpdateAPIView):
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user
