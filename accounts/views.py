from django.shortcuts import render,get_object_or_404

from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny,IsAuthenticated
from .permissions import IsAdminUser

from rest_framework_simplejwt.views import TokenObtainPairView

from .serializers import *

# Create your views here.


@api_view(['GET'])
def home(request):

    Response(
        {
            'status' : "Success",
            'message' : "Welcome to User management Rest API",
            'version' : '1.0'
        }
    )



@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):

    serializer = UserRegistrationSerializer(
        data = request.data
    )

    if serializer.is_valid():

        user = serializer.save()

        return Response({
            'message' : 'User registration Successfully',
            'user' : {
                'id' : user.id,
                'username' : user.username,
                'email' : user.email
            }
        },status=status.HTTP_201_CREATED)

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


class UserLoginView(TokenObtainPairView):

    serializer_class = UserLoginSerializer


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


@api_view(['GET','PUT','PATCH'])
@permission_classes([IsAuthenticated])
def update_profile(request):

    user = request.user

    if request.method == 'GET':
        serializer = UserProfileSerializer(user)
        return Response(serializer.data)

    serializer = UserProfileSerializer(
        user,
        data = request.data,
        partial = request.method == 'PATCH'
    )


    if serializer.is_valid():
        serializer.save()
        return Response({
            'message' : "Profile updated successfully",
            'user' : serializer.data
        })


    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def change_password(request):

    serializer = ChangePasswordSerializer(
        data = request.data,
        context = {'request' : request}
    )

    if serializer.is_valid():

        serializer.save()

        return Response({
            'message' : 'Password Change successfully'
        },status=status.HTTP_200_OK)

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


class AdminLoginView(TokenObtainPairView):

    serializer_class = AdminLoginSerializer


@api_view(['GET'])
@permission_classes([IsAuthenticated,IsAdminUser])
def admin_list_users(request):

    users = User.objects.all().order_by('-date_joined')

    serializer = AdminUserSerializer(users, many=True)

    return Response({
        'count' : users.count(),
        'users' : serializer.data
    })



@api_view(['GET'])
@permission_classes([IsAuthenticated, IsAdminUser])
def admin_user_detail(request, user_id):

    user = get_object_or_404(User, id=user_id)

    serializer = AdminUserSerializer(user)

    return Response(serializer.data)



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




@api_view(['GET'])
@permission_classes([IsAuthenticated, IsAdminUser])
def admin_user_detail(request, user_id):

    user = get_object_or_404(User, id=user_id)

    serializer = AdminUserSerializer(user)

    return Response(serializer.data)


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



@api_view(['PATCH'])
@permission_classes([IsAuthenticated, IsAdminUser])
def toggle_user_status(request, user_id):

    user = get_object_or_404(User, id=user_id)

    if 'is_active' not in request.data:
        return Response(
            {'error': 'is_active field is required'},
            status=status.HTTP_400_BAD_REQUEST
        )

    is_active = request.data['is_active']

    if not isinstance(is_active, bool):
        return Response(
            {'error': 'is_active must be true or false'},
            status=status.HTTP_400_BAD_REQUEST
        )

    user.is_active = is_active
    user.save(update_fields=['is_active'])

    return Response({
        'message': 'User status updated successfully',
        'username': user.username,
        'is_active': user.is_active
    })



@api_view(['DELETE'])
@permission_classes([IsAuthenticated, IsAdminUser])
def admin_delete_user(request, user_id):

    user = get_object_or_404(User, id=user_id)

    # Prevent deleting the currently logged-in admin
    if user.id == request.user.id:
        return Response(
            {'error': 'You cannot delete your own admin account'},
            status=status.HTTP_400_BAD_REQUEST
        )

    username = user.username

    user.delete()

    return Response({
        'message': 'User deleted successfully',
        'username': username
    }, status=status.HTTP_200_OK)



@api_view(['GET'])
@permission_classes([IsAuthenticated, IsAdminUser])
def admin_dashboard_stats(request):

    total_users = User.objects.count()

    active_users = User.objects.filter(
        is_active=True
    ).count()

    inactive_users = User.objects.filter(
        is_active=False
    ).count()

    staff_users = User.objects.filter(
        is_staff=True
    ).count()

    normal_users = User.objects.filter(
        is_staff=False
    ).count()

    return Response({
        'total_users': total_users,
        'active_users': active_users,
        'inactive_users': inactive_users,
        'staff_users': staff_users,
        'normal_users': normal_users
    })
