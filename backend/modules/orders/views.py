from .serializers import OrdersSerializer, OrderDetailsSerializer, PaymentsSerializer, SendsSerializer
from .models import Orders, OrderDetails, Payments, Sends
from rest_framework import status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from django.db.models import Prefetch

class Order(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, id=None):
        queryset = Orders.objects.prefetch_related(
            Prefetch(
                'orderdetails_set',
                queryset=OrderDetails.objects.select_related('product')
            ),
            Prefetch(
                'payments_set'
            ),
            Prefetch(
                'sends_set'
            )
        ).select_related('client', 'user')

        if id:
            try:
                order = queryset.get(id=id)
            except Orders.DoesNotExist:
                return Response(
                    {'message': 'Orden no existe'},
                    status=status.HTTP_404_NOT_FOUND
                )

            serializer = OrdersSerializer(order)
        else:
            if not queryset.exists():
                return Response(
                    {'message': 'Ordenes no encontradas'},
                    status=status.HTTP_404_NOT_FOUND
                )

            serializer = OrdersSerializer(queryset, many=True)

        return Response({
            'data': serializer.data,
            'message': 'Ordenes obtenidas'
        }, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = OrdersSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            'data': serializer.data,
            'message': 'Orden creada'
        }, status=status.HTTP_201_CREATED)

    def patch(self, request, id=None):
        if not id:
            return Response(
                {'message': 'Proporcione un id'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            order = Orders.objects.get(id=id)
        except Orders.DoesNotExist:
            return Response(
                {'message': 'Orden no existe'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = OrdersSerializer(order, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            'data': serializer.data,
            'message': 'Orden actualizada'
        }, status=status.HTTP_200_OK)

    def delete(self, request, id=None):
        if not id:
            return Response(
                {'message': 'Proporcione un id'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            order = Orders.objects.get(id=id)
        except Orders.DoesNotExist:
            return Response(
                {'message': 'Orden no existe'},
                status=status.HTTP_404_NOT_FOUND
            )

        order.delete()
        return Response({'message': 'Orden eliminada'}, status=status.HTTP_204_NO_CONTENT)

class OrderDetail(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, id=None):
        queryset = OrderDetails.objects.select_related('order', 'product')

        if id:
            try:
                order_detail = queryset.get(id=id)
            except OrderDetails.DoesNotExist:
                return Response(
                    {'message': 'Detalle de orden no existe'},
                    status=status.HTTP_404_NOT_FOUND
                )

            serializer = OrderDetailsSerializer(order_detail)
        else:
            if not queryset.exists():
                return Response(
                    {'message': 'Detalles de órdenes no encontrados'},
                    status=status.HTTP_404_NOT_FOUND
                )

            serializer = OrderDetailsSerializer(queryset, many=True)

        return Response({
            'data': serializer.data,
            'message': 'Detalles obtenidos'
        }, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = OrderDetailsSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            'data': serializer.data,
            'message': 'Detalle de orden creado'
        }, status=status.HTTP_201_CREATED)

    def patch(self, request, id=None):
        if not id:
            return Response(
                {'message': 'Proporcione un id'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            order_detail = OrderDetails.objects.get(id=id)
        except OrderDetails.DoesNotExist:
            return Response(
                {'message': 'Detalle de orden no existe'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = OrderDetailsSerializer(order_detail, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            'data': serializer.data,
            'message': 'Detalle de orden actualizado'
        }, status=status.HTTP_200_OK)

    def delete(self, request, id=None):
        if not id:
            return Response(
                {'message': 'Proporcione un id'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            order_detail = OrderDetails.objects.get(id=id)
        except OrderDetails.DoesNotExist:
            return Response(
                {'message': 'Detalle de orden no existe'},
                status=status.HTTP_404_NOT_FOUND
            )

        order_detail.delete()
        return Response({'message': 'Detalle de orden eliminado'}, status=status.HTTP_204_NO_CONTENT)

class Payment(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, id=None):
        queryset = Payments.objects.select_related('order')

        if id:
            try:
                payment = queryset.get(id=id)
            except Payments.DoesNotExist:
                return Response(
                    {'message': 'Pago no existe'},
                    status=status.HTTP_404_NOT_FOUND
                )

            serializer = PaymentsSerializer(payment)
        else:
            if not queryset.exists():
                return Response(
                    {'message': 'Pagos no encontrados'},
                    status=status.HTTP_404_NOT_FOUND
                )

            serializer = PaymentsSerializer(queryset, many=True)

        return Response({
            'data': serializer.data,
            'message': 'Pagos obtenidos'
        }, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = PaymentsSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            'data': serializer.data,
            'message': 'Pago creado'
        }, status=status.HTTP_201_CREATED)

    def patch(self, request, id=None):
        if not id:
            return Response(
                {'message': 'Proporcione un id'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            payment = Payments.objects.get(id=id)
        except Payments.DoesNotExist:
            return Response(
                {'message': 'Pago no existe'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = PaymentsSerializer(payment, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            'data': serializer.data,
            'message': 'Pago actualizado'
        }, status=status.HTTP_200_OK)

    def delete(self, request, id=None):
        if not id:
            return Response(
                {'message': 'Proporcione un id'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            payment = Payments.objects.get(id=id)
        except Payments.DoesNotExist:
            return Response(
                {'message': 'Pago no existe'},
                status=status.HTTP_404_NOT_FOUND
            )

        payment.delete()
        return Response({'message': 'Pago eliminado'}, status=status.HTTP_204_NO_CONTENT)

class Send(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, id=None):
        queryset = Sends.objects.select_related('order')

        if id:
            try:
                send = queryset.get(id=id)
            except Sends.DoesNotExist:
                return Response(
                    {'message': 'Envío no existe'},
                    status=status.HTTP_404_NOT_FOUND
                )

            serializer = SendsSerializer(send)
        else:
            if not queryset.exists():
                return Response(
                    {'message': 'Envíos no encontrados'},
                    status=status.HTTP_404_NOT_FOUND
                )

            serializer = SendsSerializer(queryset, many=True)

        return Response({
            'data': serializer.data,
            'message': 'Envíos obtenidos'
        }, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = SendsSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            'data': serializer.data,
            'message': 'Envío creado'
        }, status=status.HTTP_201_CREATED)

    def patch(self, request, id=None):
        if not id:
            return Response(
                {'message': 'Proporcione un id'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            send = Sends.objects.get(id=id)
        except Sends.DoesNotExist:
            return Response(
                {'message': 'Envío no existe'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = SendsSerializer(send, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            'data': serializer.data,
            'message': 'Envío actualizado'
        }, status=status.HTTP_200_OK)

    def delete(self, request, id=None):
        if not id:
            return Response(
                {'message': 'Proporcione un id'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            send = Sends.objects.get(id=id)
        except Sends.DoesNotExist:
            return Response(
                {'message': 'Envío no existe'},
                status=status.HTTP_404_NOT_FOUND
            )

        send.delete()
        return Response({'message': 'Envío eliminado'}, status=status.HTTP_204_NO_CONTENT)
