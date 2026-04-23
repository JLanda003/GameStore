from .models import Products, Digitals, Licenses, Physical, Stocks
from modules.validations.mixins import Validations
from rest_framework import serializers

class LicensesSerializer(Validations, serializers.ModelSerializer):
  class Meta:
    model = Licenses
    fields = ['key', 'expiredDate']

  def validate(self, data):
    digital = data.get('digital')
    
    queryset = Licenses.objects.filter(digital=digital)
    
    if self.instance:
      queryset = queryset.exclude(id=self.instance.id)

    if queryset.exists():
      raise serializers.ValidationError("Ya existe una licencias")

    return data

class DigitalSerializer(Validations, serializers.ModelSerializer):
  licenses = LicensesSerializer(source='licenses_set', many=True, read_only=True)

  class Meta:
    model = Digitals
    fields = ['size', 'platform', 'downloadUrl', 'licenses']

  def validate(self, data):
    product = data.get('product') or getattr(self.instance, 'product', None)
    
    queryset = Digitals.objects.filter(product=product)
    
    if self.instance:
      queryset = queryset.exclude(id=self.instance.id)

    if queryset.exists():
      raise serializers.ValidationError("Ya existe producto Digital")

    return data

class PhysicalSerializer(Validations, serializers.ModelSerializer):
  class Meta:
    model = Physical
    fields = ['weight', 'measure']

  def validate(self, data):
    product = data.get('product') or getattr(self.instance, 'product', None)
    
    queryset = Physical.objects.filter(product=product)
    
    if self.instance:
      queryset = queryset.exclude(id=self.instance.id)

    if queryset.exists():
      raise serializers.ValidationError("Ya existe un producto fisico")

    return data

class ProductSerializer(Validations, serializers.ModelSerializer):
  digitals = DigitalSerializer(source='digitals_set', many=True, read_only=True)
  physicals = PhysicalSerializer(source='physical_set', many=True, read_only=True)

  class Meta:
    model = Products
    fields = ['id', 'key', 'name', 'description', 'price', 'digitals', 'physicals']

  def validate(self, data):
    key = data.get('key')
    
    # Solo validar si la clave fue incluida en los datos
    if key:
      queryset = Products.objects.filter(key=key)
      
      if self.instance:
        queryset = queryset.exclude(id=self.instance.id)

      if queryset.exists():
        raise serializers.ValidationError("Ya existe un Producto registrado")

    return data

class StocksSerializer(Validations, serializers.ModelSerializer):
  product_name = serializers.CharField(source='product.name', read_only=True)

  class Meta:
    model = Stocks
    fields = ['id', 'product', 'product_name', 'digital', 'physical', 'stored', 'created', 'updated']
    read_only_fields = ['created', 'updated', 'product_name']

  def validate(self, data):
    product = data.get('product') or getattr(self.instance, 'product', None)
    digital = data.get('digital') or getattr(self.instance, 'digital', None)
    physical = data.get('physical') or getattr(self.instance, 'physical', None)

    if not digital and not physical:
        raise serializers.ValidationError("Debe tener digital o physical")

    queryset = Stocks.objects.filter(
        product=product,
        digital=digital,
        physical=physical
    )

    if self.instance:
        queryset = queryset.exclude(id=self.instance.id)

    if queryset.exists():
        raise serializers.ValidationError("Ya existe un registro de stock con estos datos")

    return data