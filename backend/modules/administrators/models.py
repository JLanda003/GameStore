from django.db import models
from django.contrib.auth.models import AbstractUser
from modules.employees.models import Employees

class Users(AbstractUser):
  employee = models.ForeignKey(Employees, on_delete=models.CASCADE, db_column='employeeId', null=True)
  email = models.CharField(max_length=50, blank=False, null=False, unique=True)
  created = models.DateTimeField(auto_now_add=True)

  USERNAME_FIELD = 'email'
  REQUIRED_FIELDS = ['username'] 

  class Meta:
    db_table = 'users'

  def __str__(self):
    return self.name

class Clients(models.Model):
  name = models.CharField(max_length=50,blank=False)
  email = models.EmailField(max_length=50, blank=False, null=False, unique=True)
  phone = models.CharField(max_length=20, blank=False, null=True, unique=True)
  address = models.CharField(max_length=255, blank=False, null=True)
  is_Active = models.BooleanField(default=True)

  class Meta:
    db_table = 'clients'
    constraints = [
        models.UniqueConstraint(
            fields=['email', 'phone'],
            name='unique_email_phone'
        )
    ]

  def __str__(self):
    return self.name