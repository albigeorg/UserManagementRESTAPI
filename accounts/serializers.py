from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import serializers
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError as DjangoValidationError
from django.contrib.auth.password_validation import validate_password
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer


class UserRegistrationSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True, min_length=8)
    password2 = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = [
            'id', 'username', 'email',
            'password', 'password2'
        ]

    def validate(self, data):

        if data['password'] != data['password2']:
            raise serializers.ValidationError({
                'password': 'Passwords do not match'
            })

        try:
            validate_password(
                data['password'],
                user=User(username=data.get('username'))
            )
        except DjangoValidationError as error:
            raise serializers.ValidationError({
                'password': error.messages
            })

        return data

    def create(self, validated_data):

        validated_data.pop('password2')

        password = validated_data.pop('password')

        return User.objects.create_user(
            password=password,
            **validated_data
        )


class UserLoginSerializer(TokenObtainPairSerializer):

    @classmethod
    def get_token(cls, user):

        token = super().get_token(user)

        token['username'] = user.username
        token['email'] = user.email

        return token


class UserProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = [
            'id', 'username', 'email',
            'first_name', 'last_name'
        ]
        read_only_fields = ['id', 'username']


class ChangePasswordSerializer(serializers.Serializer):

    old_password = serializers.CharField(write_only=True)

    new_password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    confirm_password = serializers.CharField(write_only=True)

    def validate(self, data):

        user = self.context['request'].user

        if not user.check_password(data['old_password']):
            raise serializers.ValidationError({
                'old_password': 'Current password is incorrect'
            })

        if data['new_password'] != data['confirm_password']:
            raise serializers.ValidationError({
                'confirm_password': 'Passwords do not match'
            })

        if data['old_password'] == data['new_password']:
            raise serializers.ValidationError({
                'new_password': 'New password must be different'
            })

        try:
            validate_password(data['new_password'], user=user)
        except DjangoValidationError as error:
            raise serializers.ValidationError({
                'new_password': error.messages
            })

        return data

    def save(self, **kwargs):

        user = self.context['request'].user

        user.set_password(self.validated_data['new_password'])
        user.save()

        return user


class AdminLoginSerializer(TokenObtainPairSerializer):

    def validate(self, attrs):

        data = super().validate(attrs)

        if not self.user.is_staff:
            raise serializers.ValidationError(
                'You are not authorized to access the admin panel'
            )

        return data


class AdminUserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = [
            'id', 'username', 'email',
            'first_name', 'last_name',
            'is_active', 'is_staff', 'date_joined'
        ]
        read_only_fields = ['id', 'date_joined', 'is_staff']


class AdminCreateUserSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    class Meta:
        model = User
        fields = [
            'id', 'username', 'email',
            'first_name', 'last_name', 'password'
        ]
        read_only_fields = ['id']

    def validate_password(self, value):

        user = User(
            username=self.initial_data.get('username', ''),
            email=self.initial_data.get('email', '')
        )

        try:
            validate_password(value, user=user)
        except DjangoValidationError as error:
            raise serializers.ValidationError(error.messages)

        return value

    def create(self, validated_data):

        password = validated_data.pop('password')

        return User.objects.create_user(
            password=password,
            **validated_data
        )


class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()

    def validate_refresh(self, value):
        try:
            RefreshToken(value)
        except Exception:
            raise serializers.ValidationError(
                "Invalid or expired refresh token."
            )

        return value

    def save(self, **kwargs):
        refresh_token = self.validated_data['refresh']
        token = RefreshToken(refresh_token)
        token.blacklist()