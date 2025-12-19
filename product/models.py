from django.db import models

class Pdata(models.Model):
    cname=models.CharField(max_length=50)
    pname=models.CharField(max_length=50)
    sname=models.CharField(max_length=50)

# Create your models here.
