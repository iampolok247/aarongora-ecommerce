from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password

User = get_user_model()


class UserRegistrationSerializer(serializers.ModelSerializer):
    """Serializer for user registration."""
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)
    
    class Meta:
        model = User
        fields = ('email', 'password', 'password2', 'first_name', 'last_name', 'role', 'phone_number')
        extra_kwargs = {
            'first_name': {'required': True},
            'last_name': {'required': True},
        }
    
    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Password fields didn't match."})
        
        # Validate role
        if attrs.get('role') not in ['customer', 'seller']:
            attrs['role'] = 'customer'  # Default to customer
        
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.objects.create_user(**validated_data)
        return user


class UserProfileSerializer(serializers.ModelSerializer):
    """Serializer for user profile."""
    full_name = serializers.ReadOnlyField()
    
    class Meta:
        model = User
        fields = (
            'id', 'email', 'first_name', 'last_name', 'full_name', 'role',
            'phone_number', 'profile_image', 'address', 'city', 'state',
            'country', 'zip_code', 'store_name', 'store_description',
            'store_logo', 'is_verified_seller', 'created_at'
        )
        read_only_fields = ('id', 'email', 'role', 'is_verified_seller', 'created_at')


class SellerSerializer(serializers.ModelSerializer):
    """Serializer for seller information."""
    full_name = serializers.ReadOnlyField()
    
    class Meta:
        model = User
        fields = (
            'id', 'email', 'full_name', 'store_name', 'store_description',
            'store_logo', 'is_verified_seller', 'created_at'
        )
        read_only_fields = fields


class UserListSerializer(serializers.ModelSerializer):
    """Serializer for listing users (admin use)."""
    full_name = serializers.ReadOnlyField()
    
    class Meta:
        model = User
        fields = (
            'id', 'email', 'full_name', 'role', 'is_active',
            'is_verified_seller', 'created_at'
        )
        read_only_fields = fields
