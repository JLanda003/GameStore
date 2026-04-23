from django.core.management.base import BaseCommand
from modules.employees.models import Employees

class Command(BaseCommand):
  help='Creando empleados'

  def handle(self, *args, **options):
    for i in range(5):
      Employees.objects.create(
        name=f'Empleado{i}',
        lastName=f'ApellidoGenerico{i}',
        curp=f'AGEM010100XGHN{i+1}{i}',
        birthday='20000101'
      )
    self.stdout.write(self.style.SUCCESS('Empleados creado correctamente'))