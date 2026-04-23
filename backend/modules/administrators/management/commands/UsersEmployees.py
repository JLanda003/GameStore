from django.core.management.base import BaseCommand
from modules.administrators.models import Users
from modules.employees.models import Employees

class Command(BaseCommand):
  help='Creando usuarios de empleados genericos'

  def handle(self, *args, **options):
    employees=Employees.objects.all()
    for employee in employees:
      if Users.objects.filter(employee=employee):
        self.stdout.write(self.style.WARNING('Ya existe el usuario'))
        continue

      user = Users(
        employee=employee,
        username=f'employeeName{employee.id}',
        email=f'employee{employee.id}@employee.com',
        is_staff=True
      )
      user.set_password(f'employeeName{employee.id}')
      user.save()

      self.stdout.write(self.style.SUCCESS(f'Usuario de empleado {employee.id} creados correctamente'))
