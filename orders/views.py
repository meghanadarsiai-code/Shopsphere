from django.db import transaction
from django.db.models import Sum
from django.shortcuts import get_object_or_404
from rest_framework import status, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Order, OrderItem
from .serializers import OrderSerializer
from cart.models import CartItem
from products.models import Product
from users.models import User


class OrderListCreateView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        orders = Order.objects.filter(user=request.user).prefetch_related('items')
        return Response(OrderSerializer(orders, many=True).data)

    @transaction.atomic
    def post(self, request):
        cart_items = list(CartItem.objects.select_related('product').filter(user=request.user))
        if not cart_items:
            return Response({'error': 'Your cart is empty.'}, status=status.HTTP_400_BAD_REQUEST)

        shipping_address = request.data.get('shipping_address') or request.user.address or 'Default Campus Delivery Address'
        phone_number = request.data.get('phone_number') or request.user.phone_number or '9999999999'

        total_amount = 0
        locked_products = {}

        for item in cart_items:
            product = Product.objects.select_for_update().get(id=item.product.id)
            if product.stock < item.quantity:
                return Response(
                    {'error': f'Not enough stock for {product.name} (Available: {product.stock}).'},
                    status=status.HTTP_400_BAD_REQUEST,
                )
            locked_products[product.id] = product
            total_amount += product.price * item.quantity

        order = Order.objects.create(
            user=request.user,
            total_amount=total_amount,
            shipping_address=shipping_address,
            phone_number=phone_number,
            status='CONFIRMED',
        )

        for item in cart_items:
            product = locked_products[item.product.id]
            OrderItem.objects.create(
                order=order,
                product=product,
                product_name=product.name,
                price=product.price,
                quantity=item.quantity,
            )
            product.stock -= item.quantity
            product.save()

        CartItem.objects.filter(user=request.user).delete()
        return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)


class DashboardAnalyticsView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        total_revenue = Order.objects.exclude(status='CANCELLED').aggregate(total=Sum('total_amount'))['total'] or 0
        total_orders = Order.objects.count()
        total_products = Product.objects.filter(is_active=True).count()
        total_customers = User.objects.count()
        low_stock_products = list(
            Product.objects.filter(is_active=True, stock__lte=15).values('id', 'name', 'stock', 'price')
        )
        recent_orders = OrderSerializer(Order.objects.all().prefetch_related('items')[:10], many=True).data

        return Response({
            'kpis': {
                'total_revenue': float(total_revenue),
                'total_orders': total_orders,
                'total_products': total_products,
                'total_customers': total_customers,
            },
            'low_stock': low_stock_products,
            'recent_orders': recent_orders,
        })


class OrderStatusUpdateView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def patch(self, request, pk):
        order = get_object_or_404(Order, pk=pk)
        new_status = request.data.get('status')
        valid_statuses = dict(Order.STATUS_CHOICES).keys()
        if new_status not in valid_statuses:
            return Response({'error': 'Invalid status'}, status=status.HTTP_400_BAD_REQUEST)
        order.status = new_status
        order.save()
        return Response(OrderSerializer(order).data)
