from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=25)
    age = models.PositiveIntegerField(max_length= 2)
    phone = models.BigIntegerField(max_length=10)
    address = models.CharField(max_length=100)