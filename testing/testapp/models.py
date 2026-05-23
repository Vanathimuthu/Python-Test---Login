from django.db import models

# Create your models here.


class Register(models.Model):
    name=models.CharField(max_length=225)
    email=models.EmailField(unique=True)
    password=models.CharField(max_length=225)
    class Meta:
        db_table='register'
        
