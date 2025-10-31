from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """Custom User Admin."""
    
    list_display = ('email', 'full_name', 'role', 'is_verified_seller', 'is_active', 'created_at')
    list_filter = ('role', 'is_active', 'is_verified_seller', 'created_at')
    search_fields = ('email', 'first_name', 'last_name', 'store_name')
    ordering = ('-created_at',)
    
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal Info', {'fields': ('first_name', 'last_name', 'phone_number', 'profile_image')}),
        ('Address', {'fields': ('address', 'city', 'state', 'country', 'zip_code')}),
        ('Seller Info', {'fields': ('role', 'store_name', 'store_description', 'store_logo', 'is_verified_seller')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important Dates', {'fields': ('last_login', 'created_at', 'updated_at')}),
    )
    
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'password1', 'password2', 'first_name', 'last_name', 'role'),
        }),
    )
    
    readonly_fields = ('created_at', 'updated_at', 'last_login')
