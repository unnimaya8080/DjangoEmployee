from django.db import models

# Create your models here.

class Employee(models.Model):
    id=models.IntegerField(primary_key=True)
    name=models.CharField(max_length=100)
    email=models.EmailField()
    phone=models.IntegerField()
    designation=models.CharField(max_length=100)
    salary=models.IntegerField()
    image = models.ImageField(upload_to='employee_images/')


