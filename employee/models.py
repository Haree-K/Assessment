from django.db import models

# Create your models here.
class Employee(models.Model):
    EmpId=models.IntegerField(unique=True) 
    EmpName=models.CharField(max_length=30)
    Department=models.TextField()
    location=models.TextField()
