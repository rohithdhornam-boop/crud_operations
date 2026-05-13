from django.db import models

class Student(models.Model):
    studentname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    email = models.EmailField()

    def __str__(self):
        return self.studentname