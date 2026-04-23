from django.core.management.base import BaseCommand
from modules.administrators.models import Clients
import random
import string

class Command(BaseCommand):
    help = 'Creando clientes'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Iniciando creación de clientes...'))
        
        first_names = ['Juan', 'María', 'Carlos', 'Ana', 'Pedro', 'Laura', 'Luis', 'Sofia', 'Miguel', 'Carmen']
        last_names = ['García', 'Rodríguez', 'Martínez', 'López', 'González', 'Pérez', 'Sánchez', 'Fernández', 'Torres', 'Ramírez']
        cities = ['Madrid', 'Barcelona', 'Valencia', 'Sevilla', 'Bilbao', 'Málaga', 'Murcia', 'Palma', 'Córdoba', 'Zaragoza']
        
        for i in range(10):
            first_name = random.choice(first_names)
            last_name = random.choice(last_names)
            name = f'{first_name} {last_name}'
            
            # Generar email único
            email = f'{first_name.lower()}.{last_name.lower()}{i}@example.com'
            
            # Generar teléfono único
            phone = f'6{"".join(random.choices(string.digits, k=8))}'
            
            # Generar dirección
            street_number = random.randint(1, 500)
            city = random.choice(cities)
            address = f'Calle Principal {street_number}, {city}'
            
            # Verificar si el cliente ya existe
            if Clients.objects.filter(email=email).exists():
                self.stdout.write(self.style.WARNING(f'Cliente con email {email} ya existe'))
                continue
            
            Clients.objects.create(
                name=name,
                email=email,
                phone=phone,
                address=address,
                is_Active=True
            )
            
            self.stdout.write(self.style.SUCCESS(f'Cliente {i+1} creado: {name} - {email}'))
        
        self.stdout.write(self.style.SUCCESS('Clientes creados correctamente'))
