from django.db import models
from modules.products.models import Products
from modules.administrators.models import Clients, Users

class Orders(models.Model):
  client = models.ForeignKey(Clients, on_delete=models.CASCADE, db_column='clientId')
  user = models.ForeignKey(Users, on_delete=models.CASCADE, db_column='userId')
  status = models.BooleanField()
  date = models.DateTimeField(auto_now_add=True)

  class Meta:
    db_table = 'orders'

class OrderDetails(models.Model):
  order = models.ForeignKey(Orders, on_delete=models.CASCADE, db_column='orderId')
  product = models.ForeignKey(Products, on_delete=models.CASCADE, db_column='producId')
  quantity = models.IntegerField()

  class Meta:
    db_table = 'orderDatails'

class Payments(models.Model):
  order = models.ForeignKey(Orders, on_delete=models.CASCADE, db_column='orderId')
  method = models.IntegerField()
  amount = models.IntegerField(blank=False)
  date = models.DateTimeField(auto_now_add=True)

  class Meta:
    db_table = 'payments'

class Sends(models.Model):
  order = models.ForeignKey(Orders, on_delete=models.CASCADE, db_column='orderId')
  status = models.BooleanField()
  date = models.DateTimeField(auto_now_add=True)

  class Meta:
    db_table = 'sends'