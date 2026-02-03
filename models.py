
from django.db import models

class Inverter(models.Model):
    name = models.CharField(max_length=100)
    capacity = models.CharField(max_length=50)
    price = models.IntegerField()
    warranty = models.CharField(max_length=50)
    voltage = models.CharField(max_length=50)
    features = models.TextField()

    def __str__(self):
        return self.name


class Contract(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
# Create your models here.



class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name




class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    model = models.CharField(max_length=100, blank=True, null=True)  # Added model field
    description = models.TextField(blank=True, null=True)
    price = models.IntegerField()
    image = models.ImageField(upload_to='products/')

    def __str__(self):
        # Show name + model if model exists
        if self.model:
            return f"{self.name} ({self.model})"
        return self.name







class Cart(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)


class Order(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    total_amount = models.IntegerField()

