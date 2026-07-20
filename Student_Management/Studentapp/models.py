from django.db import models

# Create your models here.
class Student(models.Model):
    studentname = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    mobile = models.BigIntegerField()
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.studentname
    