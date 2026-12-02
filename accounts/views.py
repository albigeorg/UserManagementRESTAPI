
from django.shortcuts import get_object_or_404
from django.contrib.auth.models import User

from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated

from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework.views import APIView

from .permissions import IsAdminUser

from .serializers import (
    UserRegistrationSerializer,
    UserLoginSerializer,
    UserProfileSerializer,
    ChangePasswordSerializer,
    AdminLoginSerializer,
    AdminUserSerializer,
    AdminCreateUserSerializer,
    LogoutSerializer,
)


# HOME API

@api_view(['GET'])
def home(request):

    return Response({
        'status': 'success',
        'message': 'Welcome to User Management REST API',
        'version': '1.0'
    })


# USER REGISTRATION

@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):

    serializer = UserRegistrationSerializer(data=request.data)

    if serializer.is_valid():

        user = serializer.save()

        return Response({
            'message': 'User registered successfully',
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email
            }
        }, status=status.HTTP_201_CREATED)

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# USER LOGIN

class UserLoginView(TokenObtainPairView):

    serializer_class = UserLoginSerializer


# USER PROFILE

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_profile(request):

    user = request.user

    return Response({
        'id': user.id,
        'username': user.username,
        'email': user.email,
        'is_staff': user.is_staff
    })


# UPDATE USER PROFILE

@api_view(['GET', 'PUT', 'PATCH'])
@permission_classes([IsAuthenticated])
def update_profile(request):

    user = request.user

    if request.method == 'GET':

        serializer = UserProfileSerializer(user)

        return Response(serializer.data)

    serializer = UserProfileSerializer(
        user,
        data=request.data,
        partial=request.method == 'PATCH'
    )

    if serializer.is_valid():

        serializer.save()

        return Response({
            'message': 'Profile updated successfully',
            'user': serializer.data
        })

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# CHANGE PASSWORD

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def change_password(request):

    serializer = ChangePasswordSerializer(
        data=request.data,
        context={'request': request}
    )

    if serializer.is_valid():

        serializer.save()

        return Response({
            'message': 'Password changed successfully'
        }, status=status.HTTP_200_OK)

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# ADMIN LOGIN

class AdminLoginView(TokenObtainPairView):

    serializer_class = AdminLoginSerializer


# ADMIN LIST USERS

@api_view(['GET'])
@permission_classes([IsAuthenticated, IsAdminUser])
def admin_list_users(request):

    users = User.objects.all().order_by('-date_joined')

    serializer = AdminUserSerializer(users, many=True)

    return Response({
        'count': users.count(),
        'users': serializer.data
    })


# ADMIN USER DETAIL

@api_view(['GET'])
@permission_classes([IsAuthenticated, IsAdminUser])
def admin_user_detail(request, user_id):

    user = get_object_or_404(User, id=user_id)

    serializer = AdminUserSerializer(user)

    return Response(serializer.data)


# ADMIN CREATE USER

@api_view(['POST'])
@permission_classes([IsAuthenticated, IsAdminUser])
def admin_create_user(request):

    serializer = AdminCreateUserSerializer(data=request.data)

    if serializer.is_valid():

        user = serializer.save()

        return Response({
            'message': 'User created successfully',
            'user': AdminUserSerializer(user).data
        }, status=status.HTTP_201_CREATED)

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# ADMIN UPDATE USER

@api_view(['PUT', 'PATCH'])
@permission_classes([IsAuthenticated, IsAdminUser])
def admin_update_user(request, user_id):

    user = get_object_or_404(User, id=user_id)

    serializer = AdminUserSerializer(
        user,
        data=request.data,
        partial=request.method == 'PATCH'
    )

    if serializer.is_valid():

        serializer.save()

        return Response({
            'message': 'User updated successfully',
            'user': serializer.data
        })

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# ACTIVATE / DEACTIVATE USER

@api_view(['PATCH'])
@permission_classes([IsAuthenticated, IsAdminUser])
def toggle_user_status(request, user_id):

    user = get_object_or_404(User, id=user_id)

    if 'is_active' not in request.data:

        return Response({
            'error': 'is_active field is required'
        }, status=status.HTTP_400_BAD_REQUEST)

    is_active = request.data['is_active']

    if not isinstance(is_active, bool):

        return Response({
            'error': 'is_active must be true or false'
        }, status=status.HTTP_400_BAD_REQUEST)

    user.is_active = is_active
    user.save(update_fields=['is_active'])

    return Response({
        'message': 'User status updated successfully',
        'username': user.username,
        'is_active': user.is_active
    })


# ADMIN DELETE USER

@api_view(['DELETE'])
@permission_classes([IsAuthenticated, IsAdminUser])
def admin_delete_user(request, user_id):

    user = get_object_or_404(User, id=user_id)

    if user.id == request.user.id:

        return Response({
            'error': 'You cannot delete your own admin account'
        }, status=status.HTTP_400_BAD_REQUEST)

    if user.is_superuser:

        return Response({
            'error': 'Superuser accounts cannot be deleted through this API'
        }, status=status.HTTP_403_FORBIDDEN)

    username = user.username

    user.delete()

    return Response({
        'message': 'User deleted successfully',
        'username': username
    }, status=status.HTTP_200_OK)


# ADMIN DASHBOARD STATISTICS

@api_view(['GET'])
@permission_classes([IsAuthenticated, IsAdminUser])
def admin_dashboard_stats(request):

    total_users = User.objects.count()
    active_users = User.objects.filter(is_active=True).count()
    inactive_users = User.objects.filter(is_active=False).count()
    staff_users = User.objects.filter(is_staff=True).count()
    normal_users = User.objects.filter(is_staff=False).count()

    return Response({
        'total_users': total_users,
        'active_users': active_users,
        'inactive_users': inactive_users,
        'staff_users': staff_users,
        'normal_users': normal_users
    })


class LogoutView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = LogoutSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(
                {"message": "Logout successful."},
                status=status.HTTP_205_RESET_CONTENT
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )