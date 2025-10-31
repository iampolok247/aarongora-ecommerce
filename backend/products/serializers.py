from rest_framework import serializers
from .models import Category, Product, ProductImage, Review, Wishlist
from users.serializers import SellerSerializer


class CategorySerializer(serializers.ModelSerializer):
    """Serializer for Category model."""
    
    class Meta:
        model = Category
        fields = '__all__'
        read_only_fields = ('slug', 'created_at', 'updated_at')


class ProductImageSerializer(serializers.ModelSerializer):
    """Serializer for Product Images."""
    
    class Meta:
        model = ProductImage
        fields = ('id', 'image', 'alt_text', 'is_primary', 'created_at')
        read_only_fields = ('created_at',)


class ReviewSerializer(serializers.ModelSerializer):
    """Serializer for Product Reviews."""
    user_name = serializers.CharField(source='user.full_name', read_only=True)
    
    class Meta:
        model = Review
        fields = (
            'id', 'user', 'user_name', 'rating', 'title', 'comment',
            'is_verified_purchase', 'is_approved', 'created_at', 'updated_at'
        )
        read_only_fields = ('user', 'is_verified_purchase', 'created_at', 'updated_at')


class ProductListSerializer(serializers.ModelSerializer):
    """Serializer for product listing."""
    category_name = serializers.CharField(source='category.name', read_only=True)
    seller_name = serializers.CharField(source='seller.store_name', read_only=True)
    average_rating = serializers.ReadOnlyField()
    
    class Meta:
        model = Product
        fields = (
            'id', 'name', 'slug', 'short_description', 'price', 'discount_price',
            'final_price', 'discount_percentage', 'main_image', 'category',
            'category_name', 'seller', 'seller_name', 'stock', 'in_stock',
            'is_featured', 'average_rating', 'status', 'created_at'
        )
        read_only_fields = ('slug', 'created_at')


class ProductDetailSerializer(serializers.ModelSerializer):
    """Serializer for product details."""
    category_name = serializers.CharField(source='category.name', read_only=True)
    seller_info = SellerSerializer(source='seller', read_only=True)
    images = ProductImageSerializer(many=True, read_only=True)
    reviews = ReviewSerializer(many=True, read_only=True)
    average_rating = serializers.ReadOnlyField()
    discount_percentage = serializers.ReadOnlyField()
    final_price = serializers.ReadOnlyField()
    
    class Meta:
        model = Product
        fields = '__all__'
        read_only_fields = ('slug', 'seller', 'views', 'sales_count', 'created_at', 'updated_at')


class ProductCreateUpdateSerializer(serializers.ModelSerializer):
    """Serializer for creating/updating products."""
    
    class Meta:
        model = Product
        fields = (
            'name', 'description', 'short_description', 'price', 'discount_price',
            'stock', 'sku', 'brand', 'main_image', 'category', 'meta_title',
            'meta_description', 'is_featured'
        )
    
    def validate(self, attrs):
        if attrs.get('discount_price') and attrs['discount_price'] >= attrs['price']:
            raise serializers.ValidationError({
                'discount_price': 'Discount price must be less than regular price.'
            })
        return attrs


class WishlistSerializer(serializers.ModelSerializer):
    """Serializer for Wishlist."""
    product = ProductListSerializer(read_only=True)
    product_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = Wishlist
        fields = ('id', 'product', 'product_id', 'created_at')
        read_only_fields = ('user', 'created_at')
