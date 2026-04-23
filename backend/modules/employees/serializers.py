
from .models import Employees
from modules.validations.mixins import Validations
from django.db.models import Q
from rest_framework import serializers

class EmployeeSerializer(Validations, serializers.ModelSerializer):
  class Meta:
    model = Employees
    fields = '__all__'

  def update(self, instance, validated_data):

    for attr, value in validated_data.items():
      setattr(instance, attr, value)

    instance.save()
    return instance

  def validate(self, data):
    curp = data.get('curp')
    phone = data.get('phone')

    # Solo validar si curp o phone fueron incluidos en los datos
    if curp or phone:
      queryset = Employees.objects.none()
      if curp:
        queryset = queryset | Employees.objects.filter(curp=curp)
      if phone:
        queryset = queryset | Employees.objects.filter(phone=phone)

      if self.instance:
        queryset = queryset.exclude(id=self.instance.id)

      if queryset.exists():
        raise serializers.ValidationError("Ya existe un Empleado con esta curp y/o telefono")

    return data