from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
import string, random

from modules.products.models import Products, Digitals, Licenses, Physical, Stocks


class Command(BaseCommand):
    help = 'Creando Productos, Digitales, Físicos, Licencias y Stock'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Iniciando carga de datos'))

        # 1. PRODUCTOS
        for i in range(5):
            product = Products.objects.create(
                key=generator_key(),
                name=f'Producto {i}',
                description=f'Descripción del producto {i}',
                price=int(''.join(random.choices('123456789', k=3)))
            )

            self.stdout.write(self.style.SUCCESS(f'Producto creado: {product.name}'))

            # 2. DIGITALES
            digital = Digitals.objects.create(
                product=product,
                size=(i + 1) * 1024,
                platform=i,
                downloadUrl=generator_downloadUrl(i)
            )

            self.stdout.write(self.style.SUCCESS(f'Digital creado para {product.name}'))

            # 3. LICENCIAS
            Licenses.objects.create(
                digital=digital,
                key=generator_key(),
                expiredDate=timezone.now() + timedelta(days=365)
            )

            self.stdout.write(self.style.SUCCESS('Licencia creada'))

            create_stock(
                is_digital=True,
                product=product,
                digital=digital
            )

            self.stdout.write(self.style.SUCCESS('Stock digital creado'))

            physical = Physical.objects.create(
                product=product,
                weight=random.choice([1, 2, 3]),
                measure=f'{i*100-(i*i)} * {i*20 - (i*(i-1))}'
            )

            self.stdout.write(self.style.SUCCESS('Producto físico creado'))

            create_stock(
                is_digital=False,
                product=product,
                physical=physical
            )

            self.stdout.write(self.style.SUCCESS('Stock físico creado'))

        self.stdout.write(self.style.SUCCESS('Proceso finalizado'))

def generator_key():
    A = lambda: ''.join(random.choices(string.ascii_uppercase, k=3)) + ''.join(random.choices('123456789', k=2))
    B = lambda: ''.join(random.choices(string.digits, k=3)) + ''.join(random.choices(string.ascii_uppercase, k=2))

    return f"{A()}-{B()}-{A()}-{B()}-{B()}-{A()}-{B()}-{A()}"


def generator_downloadUrl(id):
    base = 'https://downloadgame.com/'

    key_section_one = ''.join(random.choices(string.ascii_uppercase, k=10))
    key_section_two = ''.join(random.choices(string.digits, k=10))

    return f"{base}?{key_section_one}{id}{id+1}.{key_section_two}.{id}{id-1}"


def create_stock(is_digital, product, digital=None, physical=None):
    Stocks.objects.create(
        product=product,
        digital=digital if is_digital else None,
        physical=physical if not is_digital else None,
        stored=1
    )