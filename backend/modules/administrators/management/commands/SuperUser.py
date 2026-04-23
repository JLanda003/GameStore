from django.core.management.base import BaseCommand
from modules.administrators.models import Users

class Command(BaseCommand):
  help='Creando Super usuario'

  def handle(self, *args, **options):
    if Users.objects.filter(email='admin@admin.com').exists():
      self.stdout.write(self.style.WARNING('Ya existe usuario'))
      return

    user = Users(
      username='admin',
      email='admin@admin.com',
      is_superuser=True
    )
    user.set_password('admin123')
    user.save()

    self.stdout.write(self.style.SUCCESS('SuperUser creado correctamente'))
