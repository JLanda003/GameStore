from .models import Orders, OrderDetails, Payments, Sends
from modules.validations.mixins import Validations
from rest_framework import serializers

class SendsSerializer(Validations, serializers.ModelSerializer):
    class Meta:
        model = Sends
        fields = ['id', 'order', 'status', 'date']
        read_only_fields = ['date']

    def validate(self, data):
        # Solo validar si se está creando o si 'order' fue modificado
        if not self.instance or 'order' in data:
            order = data.get('order')
            if order:
                queryset = Sends.objects.filter(order=order)
                
                if self.instance:
                    queryset = queryset.exclude(id=self.instance.id)

                if queryset.exists():
                    raise serializers.ValidationError("Ya existe un envío para esta orden")

        return data

class PaymentsSerializer(Validations, serializers.ModelSerializer):
    class Meta:
        model = Payments
        fields = ['id', 'order', 'method', 'amount', 'date']
        read_only_fields = ['date']

    def validate(self, data):
        # Solo validar si se está creando o si 'order' o 'method' fueron modificados
        if not self.instance or 'order' in data or 'method' in data:
            order = data.get('order') or getattr(self.instance, 'order', None)
            method = data.get('method') or getattr(self.instance, 'method', None)
            
            if order and method:
                queryset = Payments.objects.filter(order=order, method=method)
                
                if self.instance:
                    queryset = queryset.exclude(id=self.instance.id)

                if queryset.exists():
                    raise serializers.ValidationError("Ya existe un pago con este método para esta orden")

        return data

class OrderDetailsSerializer(Validations, serializers.ModelSerializer):
    class Meta:
        model = OrderDetails
        fields = ['id', 'order', 'product', 'quantity']

    def validate(self, data):
        order = data.get('order') or getattr(self.instance, 'order', None)
        product = data.get('product') or getattr(self.instance, 'product', None)
        
        queryset = OrderDetails.objects.filter(order=order, product=product)
        
        if self.instance:
            queryset = queryset.exclude(id=self.instance.id)

        if queryset.exists():
            raise serializers.ValidationError("Ya existe este producto en la orden")

        if data.get('quantity', 0) <= 0:
            raise serializers.ValidationError("La cantidad debe ser mayor a 0")

        return data

class OrdersSerializer(Validations, serializers.ModelSerializer):
    client_name = serializers.CharField(source='client.name', read_only=True)
    user_name = serializers.CharField(source='user.username', read_only=True)
    order_details = OrderDetailsSerializer(source='orderdetails_set', many=True, read_only=True)
    payments = PaymentsSerializer(source='payments_set', many=True, read_only=True)
    sends = SendsSerializer(source='sends_set', many=True, read_only=True)

    class Meta:
        model = Orders
        fields = ['id', 'client', 'client_name', 'user', 'user_name', 'status', 'date', 'order_details', 'payments', 'sends']
        read_only_fields = ['date', 'client_name', 'user_name']

    def validate(self, data):
        client = data.get('client') or getattr(self.instance, 'client', None)
        user = data.get('user') or getattr(self.instance, 'user', None)

        if not client:
            raise serializers.ValidationError("Debe proporcionar un cliente")

        if not user:
            raise serializers.ValidationError("Debe proporcionar un usuario")

        return data
