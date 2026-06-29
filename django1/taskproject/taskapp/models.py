
from django.db import models

class IDCard(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    address = models.TextField()
    student_class = models.CharField(max_length=20)
    section = models.CharField(max_length=10)
    photo = models.ImageField(upload_to='id_photos/')

    def __str__(self):
        return self.name