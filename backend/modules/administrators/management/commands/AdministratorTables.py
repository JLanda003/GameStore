from django.core.management.base import BaseCommand
from django.db import connection

class Command(BaseCommand):
  help='Reseed de tablas(s)'

  def add_arguments(self, parser):
    parser.add_argument(
      '--tables',
      nargs='+',
      type=str,
      help='Listado de tablas que se le hara reseed'
    )

  def handle(self, *args, **options):
    tables = options['tables']
    
    for table in tables:
      print(f'Iniciando Seed de la tabla "{table}"')
      with connection.cursor() as cursor:
        cursor.execute(f"""
            SELECT setval(
                pg_get_serial_sequence('"{table}"', 'id'),
                COALESCE(MAX(id), 0) + 1,
                false
            ) FROM "{table}";
        """)
      print(f'Finalizando Seed de la tabla "{table}"')