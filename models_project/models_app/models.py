from django.db import models

class student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    age = models.PositiveIntegerField()
    dob = models.DateField()

    def __str__(self):
        return self.name

