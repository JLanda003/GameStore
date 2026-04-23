from django.db import models

class Employees(models.Model):
  name = models.CharField(max_length=50, blank=False)
  lastName = models.CharField(max_length=50, blank=False, null=True)
  middleName = models.CharField(max_length=50, blank=False, null=True)
  curp = models.CharField(max_length=20, blank=False, null=True, unique=True)
  phone = models.CharField(max_length=20, blank=False, null=True, unique=True)
  sex = models.CharField(max_length=1, blank=False, null=True)
  birthday = models.DateField(null=False)
  placeOfBirth = models.CharField(max_length=2, blank=False, null=True)
  is_Active = models.BooleanField(default=True)
  created = models.DateTimeField(auto_now_add=True)

  class Meta:
    db_table = 'employees'

  def __str__(self):
    return self.name