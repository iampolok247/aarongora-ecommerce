from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Order, OrderItem
from products.models import Product


class OrderViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Order management
    """
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_staff or user.role == 'admin':
            return Order.objects.all()
        elif user.role == 'seller':
            # Sellers see orders containing their products
            return Order.objects.filter(
                items__product__seller=user
            ).distinct()
        else:
            # Customers see only their orders
            return Order.objects.filter(user=user)

    def create(self, request):
        """Create a new order from cart items"""
        cart_items = request.data.get('items', [])
        shipping_address = request.data.get('shipping_address', '')
        payment_method = request.data.get('payment_method', 'cash_on_delivery')

        if not cart_items:
            return Response(
                {'error': 'No items in cart'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Calculate total
        total_amount = 0
        order_items_data = []

        for item in cart_items:
            product = get_object_or_404(Product, id=item['product_id'])
            quantity = item['quantity']
            
            if product.stock < quantity:
                return Response(
                    {'error': f'Insufficient stock for {product.name}'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            price = product.price
            total_amount += price * quantity
            order_items_data.append({
                'product': product,
                'quantity': quantity,
                'price': price
            })

        # Create order
        order = Order.objects.create(
            user=request.user,
            total_amount=total_amount,
            shipping_address=shipping_address,
            payment_method=payment_method
        )

        # Create order items and update stock
        for item_data in order_items_data:
            OrderItem.objects.create(
                order=order,
                product=item_data['product'],
                quantity=item_data['quantity'],
                price=item_data['price']
            )
            # Update product stock
            product = item_data['product']
            product.stock -= item_data['quantity']
            product.save()

        return Response(
            {'order_id': order.id, 'message': 'Order created successfully'},
            status=status.HTTP_201_CREATED
        )

    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        """Cancel an order"""
        order = self.get_object()
        
        if order.status in ['delivered', 'cancelled']:
            return Response(
                {'error': 'Cannot cancel this order'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        order.status = 'cancelled'
        order.save()
        
        # Restore product stock
        for item in order.items.all():
            product = item.product
            product.stock += item.quantity
            product.save()
        
        return Response({'message': 'Order cancelled successfully'})

    @action(detail=True, methods=['post'])
    def update_status(self, request, pk=None):
        """Update order status (Admin/Seller only)"""
        order = self.get_object()
        new_status = request.data.get('status')
        
        valid_statuses = ['pending', 'confirmed', 'processing', 'shipped', 'delivered', 'cancelled']
        if new_status not in valid_statuses:
            return Response(
                {'error': 'Invalid status'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        order.status = new_status
        order.save()
        
        return Response({'message': f'Order status updated to {new_status}'})
