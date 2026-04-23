from django.core.management.base import BaseCommand
from modules.orders.models import Orders, OrderDetails, Payments, Sends
from modules.administrators.models import Clients, Users
from modules.products.models import Products
from datetime import datetime, timedelta
import random

class Command(BaseCommand):
    help = 'Creando órdenes, detalles, pagos y envíos'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Iniciando creación de datos de órdenes...'))
        
        # Verificar que existan clientes, usuarios y productos
        clients = Clients.objects.all()
        users = Users.objects.all()
        products = Products.objects.all()
        
        if not clients.exists():
            self.stdout.write(self.style.ERROR('No hay clientes registrados. Ejecute primero el comando de administrators.'))
            return
            
        if not users.exists():
            self.stdout.write(self.style.ERROR('No hay usuarios registrados. Ejecute primero el comando de administrators.'))
            return
            
        if not products.exists():
            self.stdout.write(self.style.ERROR('No hay productos registrados. Ejecute primero el comando de products.'))
            return
        
        # Crear órdenes
        self.create_orders(clients, users, products)
        
        self.stdout.write(self.style.SUCCESS('Datos de órdenes creados correctamente'))

    def create_orders(self, clients, users, products):
        self.stdout.write(self.style.SUCCESS('Creando órdenes...'))
        
        for i in range(5):
            client = random.choice(list(clients))
            user = random.choice(list(users))
            
            order = Orders.objects.create(
                client=client,
                user=user,
                status=random.choice([True, False])
            )
            
            self.stdout.write(self.style.SUCCESS(f'Orden {i+1} creada'))
            
            # Crear detalles de la orden
            self.create_order_details(order, products)
            
            # Crear pagos
            self.create_payments(order)
            
            # Crear envíos
            self.create_sends(order)

    def create_order_details(self, order, products):
        self.stdout.write(self.style.SUCCESS(f'  Creando detalles para orden {order.id}...'))
        
        # Añadir entre 1 y 3 productos por orden
        num_products = random.randint(1, 3)
        selected_products = random.sample(list(products), min(num_products, products.count()))
        
        for product in selected_products:
            if OrderDetails.objects.filter(order=order, product=product).exists():
                self.stdout.write(self.style.WARNING(f'    Ya existe el producto {product.name} en esta orden'))
                continue
            
            OrderDetails.objects.create(
                order=order,
                product=product,
                quantity=random.randint(1, 5)
            )
            
            self.stdout.write(self.style.SUCCESS(f'    Detalle agregado: {product.name}'))

    def create_payments(self, order):
        self.stdout.write(self.style.SUCCESS(f'  Creando pagos para orden {order.id}...'))
        
        # Crear entre 1 y 2 pagos por orden
        num_payments = random.randint(1, 2)
        
        for i in range(num_payments):
            method = random.randint(1, 3)  # 1: Tarjeta, 2: Transferencia, 3: Efectivo
            
            if Payments.objects.filter(order=order, method=method).exists():
                self.stdout.write(self.style.WARNING(f'    Ya existe un pago con este método para esta orden'))
                continue
            
            payment_date = order.date + timedelta(days=random.randint(1, 5))
            
            Payments.objects.create(
                order=order,
                method=method,
                amount=random.randint(50, 500),
                date=payment_date
            )
            
            method_name = {1: 'Tarjeta', 2: 'Transferencia', 3: 'Efectivo'}.get(method, 'Desconocido')
            self.stdout.write(self.style.SUCCESS(f'    Pago creado: {method_name}'))

    def create_sends(self, order):
        self.stdout.write(self.style.SUCCESS(f'  Creando envíos para orden {order.id}...'))
        
        if Sends.objects.filter(order=order).exists():
            self.stdout.write(self.style.WARNING(f'    Ya existe un envío para esta orden'))
            return
        
        send_date = order.date + timedelta(days=random.randint(5, 15))
        
        Sends.objects.create(
            order=order,
            status=random.choice([True, False]),
            date=send_date
        )
        
        self.stdout.write(self.style.SUCCESS(f'    Envío creado'))
