from django.db import models

# Create your models here.
class User(models.Model):
    username = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    mobile = models.BigIntegerField()
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.username
    
class product(models.Model):
    name = models.CharField(max_length=200)
    product_image = models.ImageField(upload_to="products/")

    def __str__(self):
        return self.name