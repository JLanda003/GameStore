from .models import Users, Clients
from modules.validations.mixins import Validations
from django.db.models import Q
from django.contrib.auth import authenticate
from rest_framework import serializers

class LoginSerializer(Validations, serializers.Serializer):
  email  = serializers.EmailField()
  password  = serializers.CharField()

  def validate(self, data):
    user = authenticate(
      username = data['email'],
      password = data['password']
    )

    if not user:
      raise serializers.ValidationError('Credenciales inválidas')

    data['user'] = user

    return data

class UserSerializer(Validations, serializers.ModelSerializer):

  class Meta:
    model = Users
    fields = ["id", "employee", "email", "username", "password", "is_superuser", "is_staff"]
    extra_kwargs = {"password": {"write_only": True}}

  def create(self, validated_data):
    password = validated_data.pop("password")
    user = Users(**validated_data)
    user.set_password(password)
    user.save()

    return user

  def update(self, instance, validated_data):
    password = validated_data.pop("password")

    for attr, value in validated_data.items():
      setattr(instance, attr, value)

    if password:
      instance.set_password(password)

    instance.save()
    return instance

class ClientSerializer(Validations, serializers.ModelSerializer):
  class Meta:
    model = Clients
    fields = ["id", "name", "email", "phone", "address"]

  def update(self, instance, validated_data):

    for attr, value in validated_data.items():
      setattr(instance, attr, value)

    instance.save()
    return instance

  def validate(self, data):
    email = data.get('email')
    phone = data.get('phone')

    # Solo validar si email o phone fueron incluidos en los datos
    if email or phone:
      queryset = Clients.objects.none()
      if email:
        queryset = queryset | Clients.objects.filter(email=email)
      if phone:
        queryset = queryset | Clients.objects.filter(phone=phone)

      if self.instance:
        queryset = queryset.exclude(id=self.instance.id)

      if queryset.exists():
        raise serializers.ValidationError("Ya existe un cliente con este email y/o telefono")

    return data