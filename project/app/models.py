from django.db import models

# Create your models here.

class Student(models.Model):
    name=models.CharField(max_length=100)
    age=models.IntegerField()
    email=models.EmailField(unique=True)

    def __str__(self):
        return self.name


class Task(models.Model):
    name=models.CharField(max_length=255)
    completed=models.BooleanField(default=False)
    def __str__(self):
       return self.name