from django.db import models

# Create your models here.

class StudentModel(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    subject = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phno = models.CharField(max_length=10)
    address = models.TextField()