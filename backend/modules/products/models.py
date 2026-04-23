from django.db import models

class Products(models.Model):
  key = models.CharField(max_length=50, blank=False, null=False, unique=True)
  name = models.CharField(max_length=48, blank=False)
  description = models.CharField(max_length=50, blank=False)
  price = models.IntegerField(blank=False)
  created = models.DateTimeField(auto_now_add=True)

  class Meta:
    db_table = 'products'

class Digitals(models.Model):
  product = models.ForeignKey(Products, on_delete=models.CASCADE, db_column='productId', null=True, blank=False)
  size = models.CharField(max_length=50, blank=False)
  platform = models.IntegerField()
  downloadUrl = models.CharField(max_length=250)

  class Meta:
    db_table = 'digitals'

class Licenses(models.Model):
  digital = models.ForeignKey(Digitals, on_delete=models.CASCADE, db_column='digitalId', null=True, blank=False)
  key = models.CharField(max_length=48, blank=False)
  expiredDate = models.DateTimeField()

  class Meta:
    db_table = 'licenses'


class WeightChoices(models.IntegerChoices):
    LIGHT = 1, 'Light'
    MEDIUM = 2, 'Medium'
    HEAVY = 3, 'Heavy'

class Physical(models.Model):
  product = models.ForeignKey(Products, on_delete=models.CASCADE, db_column='productId', null=True, blank=False)
  weight = models.IntegerField(choices=WeightChoices.choices)
  measure = models.CharField(max_length=50, blank=False)

  class Meta:
    db_table = 'physical'

class Stocks(models.Model):
  product = models.ForeignKey(Products, on_delete=models.CASCADE, db_column='productId')
  digital = models.ForeignKey(Digitals, on_delete=models.CASCADE, db_column='digitalId', null=True, blank=False)
  physical = models.ForeignKey(Physical, on_delete=models.CASCADE, db_column='physicalId', null=True, blank=False)
  stored = models.IntegerField(blank=False)
  created = models.DateTimeField(auto_now_add=True)
  updated = models.DateTimeField(null=True)

  class Meta:
    db_table = 'stocks'
