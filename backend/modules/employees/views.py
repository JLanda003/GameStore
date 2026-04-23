from .serializers import EmployeeSerializer
from .models import Employees
from rest_framework import status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

class Employee(APIView):
  permission_classes = [IsAuthenticated]

  def get(self, request, id=None):
    if id:
      try:
        employee = Employees.objects.get(id=id)
        serializer = EmployeeSerializer(employee)
      except Employees.DoesNotExist:
        return Response({'message': 'Colaborador no existe'}, status=status.HTTP_404_NOT_FOUND)
    else:
      employees = Employees.objects.all()
      if not employees.exists():
        return Response({'message': 'Colaborador no existe'}, status=status.HTTP_404_NOT_FOUND)
      serializer = EmployeeSerializer(employees, many=True)

    return Response({
      'data': serializer.data,
      'message': 'Colaboradores obtenidos'
    }, status=status.HTTP_200_OK)

  def patch(self, request, id=None):
    if not id:
      return Response({'message': 'Proporcione un id'}, status=status.HTTP_400_BAD_REQUEST)

    try:
      employee = Employees.objects.get(id=id)
    except employee.DoesNotExist:
      return Response({'message': 'Colaborador no existe'}, status=status.HTTP_404_NOT_FOUND)

    serializer = EmployeeSerializer(employee, data=request.data, partial=True)

    serializer.is_valid(raise_exception=True)
    serializer.save()

    return Response({
      'data': serializer.data,
      'message': 'Colaborador actualizado'
    }, status=status.HTTP_200_OK)

  def post(self, request, *args, **kwargs):
    serializer = EmployeeSerializer(data=request.data)

    if not serializer.is_valid():
      return Response({
        'data': request.data,
        'message': serializer.errors
      }, status=status.HTTP_400_BAD_REQUEST)

    serializer.save()
    return Response({
      'data': serializer.validated_data,
      'message': 'Colaborador creado'
    }, status=status.HTTP_201_CREATED)

  def delete(self, request, id=None):
    if not id:
      return Response({'message': 'Proporcione un id'}, status=status.HTTP_400_BAD_REQUEST)

    try:
      employee = Employees.objects.get(id=id)
    except Employees.DoesNotExist:
      return Response({'message': 'Colaborador no existe'}, status=status.HTTP_404_NOT_FOUND)

    employee.delete()
    return Response({'message': 'Colaborador eliminado'}, status=status.HTTP_204_NO_CONTENT)