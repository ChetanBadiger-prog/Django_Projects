from django.db import models

class Student(models.Model):
    username = models.CharField(max_length=200)
    email = models.EmailField()
    password = models.CharField(max_length=200)

    def __str__(self):
        return self.username
    
class User(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.BigIntegerField()
    password = models.CharField(max_length=200)

    def __str__(self):
        return self.name
    
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField()
    address = models.TextField()
    dob = models.DateField()

    def __str__(self):
        return f"profile of {self.user.name}"
    
class catagory(models.Model):
    catagory = models.CharField(max_length=200)

    def __str__(self):
        return self.catagory

class Product(models.Model):
    catagory = models.ForeignKey(catagory, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name
    
