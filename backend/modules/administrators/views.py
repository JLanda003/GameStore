from .serializers import LoginSerializer, ClientSerializer, UserSerializer
from .models import Users, Clients
from rest_framework import status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import AuthenticationFailed


class Login(APIView):
  def post(self, request, format=None):
    serializer = LoginSerializer(data=request.data)

    if not serializer.is_valid():
      raise AuthenticationFailed("Usuario y/o contrseña incorrectos")
    
    user =serializer.validated_data['user']

    token = RefreshToken.for_user(user)

    return Response({
      'refresh': str(token),
      'access': str(token.access_token),
      'isAdmin': user.is_superuser is None
    }, status=status.HTTP_200_OK)

class User(APIView):
  permission_classes = [IsAuthenticated]

  def get(self, request, id=None):
    if id:
      try:
        user = Users.objects.get(id=id)
        serializer = UserSerializer(user)
      except user.DoesNotExist:
        return Response({'message': 'Usuario no existe'}, status=status.HTTP_404_NOT_FOUND)
    else:
      user = Users.objects.all()
      if not user.exists():
        return Response({'message': 'Usuario no existe'}, status=status.HTTP_404_NOT_FOUND)
      serializer = UserSerializer(user, many=True)

    return Response({
      'data': serializer.data,
      'message': 'Usuarios obtenidos'
    }, status=status.HTTP_200_OK)

  def patch(self, request, id=None):
    if not id:
      return Response({'message': 'Proporcione un id'}, status=status.HTTP_400_BAD_REQUEST)

    try:
      user = Users.objects.get(id=id)
    except Users.DoesNotExist:
      return Response({'message': 'Cliente no existe'}, status=status.HTTP_404_NOT_FOUND)

    serializer = UserSerializer(user, data=request.data, partial=True)

    serializer.is_valid(raise_exception=True)
    serializer.save()

  def post(self, request, *args, **kwargs):
    serializer = UserSerializer(data=request.data)

    serializer.is_valid(raise_exception=True)
    serializer.create()

    return Response({
      'data': serializer.validated_data,
      'message': 'Usuario creado'
    }, status=status.HTTP_201_CREATED)

  def delete(self, request, id=None):
    if not id:
      return Response({'message': 'Proporcione un id'}, status=status.HTTP_400_BAD_REQUEST)

    try:
      user = Users.objects.get(id=id)
    except Users.DoesNotExist:
      return Response({'message': 'Usuario no existe'}, status=status.HTTP_404_NOT_FOUND)

    user.delete()
    return Response({'message': 'Usuario eliminado'}, status=status.HTTP_204_NO_CONTENT)

class Client(APIView):
  permission_classes = [IsAuthenticated]

  def get(self, request, id=None):
    if id:
      try:
        client = Clients.objects.get(id=id)
        serializer = ClientSerializer(client)
      except client.DoesNotExist:
        return Response({'message': 'Cliente no existe'}, status=status.HTTP_404_NOT_FOUND)
    else:
      clients = Clients.objects.all()
      if not clients.exists():
        return Response({'message': 'Cliente no existe'}, status=status.HTTP_404_NOT_FOUND)
      serializer = ClientSerializer(clients, many=True)

    return Response({
      'data': serializer.data,
      'message': 'Clientes obtenidos'
    }, status=status.HTTP_200_OK)

  def patch(self, request, id=None):
    if not id:
      return Response({'message': 'Proporcione un id'}, status=status.HTTP_400_BAD_REQUEST)

    try:
      client = Clients.objects.get(id=id)
    except client.DoesNotExist:
      return Response({'message': 'Cliente no existe'}, status=status.HTTP_404_NOT_FOUND)

    serializer = ClientSerializer(client, data=request.data, partial=True)

    serializer.is_valid(raise_exception=True)
    serializer.save()

    return Response({
      'data': serializer.data,
      'message': 'Cliente actualizado'
    }, status=status.HTTP_200_OK)

  def post(self, request, *args, **kwargs):
    serializer = ClientSerializer(data=request.data)

    if not serializer.is_valid():
      return Response({
        'data': request.data,
        'message': serializer.errors
      }, status=status.HTTP_400_BAD_REQUEST)

    serializer.save()
    return Response({
      'data': serializer.validated_data,
      'message': 'Cliente creado'
    }, status=status.HTTP_201_CREATED)

  def delete(self, request, id=None):
    if not id:
      return Response({'message': 'Proporcione un id'}, status=status.HTTP_400_BAD_REQUEST)

    try:
      client = Clients.objects.get(id=id)
    except Clients.DoesNotExist:
      return Response({'message': 'Cliente no existe'}, status=status.HTTP_404_NOT_FOUND)

    client.delete()
    return Response({'message': 'Cliente eliminado'}, status=status.HTTP_204_NO_CONTENT)