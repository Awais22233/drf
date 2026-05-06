from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100)
    fname = models.CharField(max_length=100)
    roll = models.IntegerField()


class Product(models.Model):
    name = models.CharField(max_length=100)
    product_category = models.CharField(max_length=100)
    product_stock = models.IntegerField()
    product_color = models.CharField(max_length=50)
    product_url = models.URLField(max_length=200, blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)