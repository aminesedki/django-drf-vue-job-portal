from rest_framework import serializers
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError
from .models import Account


# Base Account Serializer (read / update profile)
class AccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = (
            "id",
            "email",
            "username",
            "role",
            "is_active",
            "is_staff",
            "created_at",
            "updated_at",
        )
        read_only_fields = (
            "id",
            "email",
            "role",
            "is_active",
            "is_staff",
            "created_at",
            "updated_at",
        )


# Registration Serializer (password hashing)
class AccountRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True,
        min_length=4,
        style={"input_type": "password"},
    )

    class Meta:
        model = Account
        fields = ("email", "username", "password")

    def create(self, validated_data):
        password = validated_data.pop("password")
        
        return Account.objects.create_user(
            password=password,
            **validated_data
        )


# Login Serializer (email + password)
class AccountLoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(
            email=data["email"],
            password=data["password"],
        )

        if not user:
            raise serializers.ValidationError("Invalid email or password")

        if not user.is_active:
            raise serializers.ValidationError("Account is disabled")

        data["user"] = user
        return data

# Admin Create / Update Serializer (optional) 
class AccountAdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = "__all__"

    def create(self, validated_data):
        password = validated_data.pop("password", None)
        user = super().create(validated_data)

        if password:
            user.set_password(password)
            user.save()

        return user
    



class TokenRefreshSerializer(serializers.Serializer):
    refresh = serializers.CharField()

    def validate(self, attrs):
        try:
            refresh = RefreshToken(attrs["refresh"])
        except TokenError:
            raise serializers.ValidationError("Invalid or expired refresh token")

        return {
            "access": str(refresh.access_token),
        }