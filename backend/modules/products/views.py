from .serializers import ProductSerializer,StocksSerializer
from .models import Products, Digitals, Stocks
from rest_framework import status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from django.db.models import Prefetch

class ProductsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, id=None):
      queryset = Products.objects.prefetch_related(
          Prefetch(
              'digitals_set',
              queryset=Digitals.objects.prefetch_related('licenses_set')
          ),
          'physical_set'
      )

      if id:
          try:
              product = queryset.get(id=id)
          except Products.DoesNotExist:
              return Response(
                  {'message': 'Producto no existe'},
                  status=status.HTTP_404_NOT_FOUND
              )

          serializer = ProductSerializer(product)
      else:
          if not queryset.exists():
              return Response(
                  {'message': 'Productos no encontrados'},
                  status=status.HTTP_404_NOT_FOUND
              )

          serializer = ProductSerializer(queryset, many=True)

      return Response({
          'data': serializer.data,
          'message': 'Productos obtenidos'
      }, status=status.HTTP_200_OK)


    def patch(self, request, id=None):
      if not id:
          return Response(
              {'message': 'Proporcione un id'},
              status=status.HTTP_400_BAD_REQUEST
          )

      try:
          product = Products.objects.get(id=id)
      except Products.DoesNotExist:
          return Response(
              {'message': 'Producto no existe'},
              status=status.HTTP_404_NOT_FOUND
          )

      serializer = ProductSerializer(product, data=request.data, partial=True)
      serializer.is_valid(raise_exception=True)
      serializer.save()

      return Response({
          'data': serializer.data,
          'message': 'Producto actualizado'
      }, status=status.HTTP_200_OK)


    def post(self, request):
      serializer = ProductSerializer(data=request.data)
      serializer.is_valid(raise_exception=True)
      serializer.save()

      return Response({
          'data': serializer.data,
          'message': 'Producto creado'
      }, status=status.HTTP_201_CREATED)

    def delete(self, request, id=None):
      if not id:
          return Response(
              {'message': 'Proporcione un id'},
              status=status.HTTP_400_BAD_REQUEST
          )

      try:
          product = Products.objects.get(id=id)
      except Products.DoesNotExist:
          return Response(
              {'message': 'Producto no existe'},
              status=status.HTTP_404_NOT_FOUND
          )

      product.delete()
      return Response({'message': 'Producto eliminado'}, status=status.HTTP_204_NO_CONTENT)

class StocksView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, id=None):
      queryset = Stocks.objects.select_related(
          'product',
          'digital',
          'physical'
      )

      if id:
          try:
              stock = queryset.get(id=id)
          except Stocks.DoesNotExist:
              return Response(
                  {'message': 'Stock no existe'},
                  status=status.HTTP_404_NOT_FOUND
              )

          serializer = StocksSerializer(stock)

      else:
          if not queryset.exists():
              return Response(
                  {'message': 'No hay registros de stock'},
                  status=status.HTTP_404_NOT_FOUND
              )

          serializer = StocksSerializer(queryset, many=True)

      return Response({
          'data': serializer.data,
          'message': 'Stock obtenido correctamente'
      }, status=status.HTTP_200_OK)

    def patch(self, request, id=None):
      if not id:
          return Response(
              {'message': 'Proporcione un id'},
              status=status.HTTP_400_BAD_REQUEST
          )

      try:
          stock = Stocks.objects.get(id=id)
      except Stocks.DoesNotExist:
          return Response(
              {'message': 'Stock no existe'},
              status=status.HTTP_404_NOT_FOUND
          )

      serializer = StocksSerializer(stock, data=request.data, partial=True)
      serializer.is_valid(raise_exception=True)
      serializer.save()

      return Response({
          'data': serializer.data,
          'message': 'Stock actualizado correctamente'
      }, status=status.HTTP_200_OK)

    def post(self, request):
      serializer = StocksSerializer(data=request.data)
      serializer.is_valid(raise_exception=True)
      serializer.save()

      return Response({
          'data': serializer.data,
          'message': 'Stock creado correctamente'
      }, status=status.HTTP_201_CREATED)

    def delete(self, request, id=None):
      if not id:
          return Response(
              {'message': 'Proporcione un id'},
              status=status.HTTP_400_BAD_REQUEST
          )

      try:
          stock = Stocks.objects.get(id=id)
      except Stocks.DoesNotExist:
          return Response(
              {'message': 'Stock no existe'},
              status=status.HTTP_404_NOT_FOUND
          )

      stock.delete()
      return Response({'message': 'Stock eliminado'}, status=status.HTTP_204_NO_CONTENT)