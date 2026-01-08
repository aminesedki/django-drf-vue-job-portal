from drf_spectacular.utils import extend_schema, OpenApiResponse
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Account
from .serializers import (
    AccountSerializer,
    AccountRegisterSerializer,
    AccountLoginSerializer,
    TokenRefreshSerializer
)


class CreateAccountView(generics.CreateAPIView):
    """
    POST /api/accounts/create/
    body: { "email": "...", "username": "...", "password": "..." }
    """
    serializer_class = AccountRegisterSerializer
    permission_classes = [permissions.AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(AccountSerializer(user).data, status=status.HTTP_201_CREATED)


class CreateTokenView(APIView):
    """
    POST /api/accounts/token/
    body: { "email": "...", "password": "..." }
    returns: { "access": "...", "refresh": "...", "user": {...} }
    """
    permission_classes = [permissions.AllowAny]
    @extend_schema(
        request=AccountLoginSerializer,   # ✅ makes Swagger show body fields
        responses={
            200: OpenApiResponse(
                response=None,
                description="Returns access & refresh tokens + user payload"
            )
        },
    )

    def post(self, request):
        serializer = AccountLoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data["user"]

        refresh = RefreshToken.for_user(user)

        return Response(
            {
                "access": str(refresh.access_token),
                "refresh": str(refresh),
                "user": AccountSerializer(user).data,
            },
            status=status.HTTP_200_OK,
        )

class TokenRefreshAPIView(APIView):
    """
    POST /api/accounts/refresh/
    body: { "refresh": "..." }
    response: { "access": "..." }
    """
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = TokenRefreshSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(serializer.validated_data, status=status.HTTP_200_OK)

class ManageAccountView(generics.RetrieveAPIView):
    """
    GET /api/accounts/me/
    """
    serializer_class = AccountSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user


