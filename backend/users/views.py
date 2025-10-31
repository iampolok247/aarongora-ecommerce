from rest_framework import viewsets, status, generics, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAdminUser
from django.contrib.auth import get_user_model
from .serializers import (
    UserRegistrationSerializer,
    UserProfileSerializer,
    UserListSerializer,
    SellerSerializer
)

User = get_user_model()


class RegisterView(generics.CreateAPIView):
    """User registration endpoint."""
    queryset = User.objects.all()
    permission_classes = (AllowAny,)
    serializer_class = UserRegistrationSerializer


class ProfileView(generics.RetrieveUpdateAPIView):
    """User profile endpoint."""
    permission_classes = (IsAuthenticated,)
    serializer_class = UserProfileSerializer
    
    def get_object(self):
        return self.request.user


class UserViewSet(viewsets.ModelViewSet):
    """ViewSet for user management (Admin only)."""
    queryset = User.objects.all()
    permission_classes = (IsAdminUser,)
    serializer_class = UserListSerializer
    
    def get_serializer_class(self):
        if self.action == 'retrieve':
            return UserProfileSerializer
        return UserListSerializer
    
    @action(detail=True, methods=['post'])
    def verify_seller(self, request, pk=None):
        """Verify a seller account."""
        user = self.get_object()
        if user.role != 'seller':
            return Response(
                {'error': 'User is not a seller'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        user.is_verified_seller = True
        user.save()
        return Response({'message': 'Seller verified successfully'})
    
    @action(detail=True, methods=['post'])
    def deactivate(self, request, pk=None):
        """Deactivate a user account."""
        user = self.get_object()
        user.is_active = False
        user.save()
        return Response({'message': 'User deactivated successfully'})
    
    @action(detail=True, methods=['post'])
    def activate(self, request, pk=None):
        """Activate a user account."""
        user = self.get_object()
        user.is_active = True
        user.save()
        return Response({'message': 'User activated successfully'})
