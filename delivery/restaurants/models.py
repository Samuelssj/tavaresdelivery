# restaurants/models.py
from django.db import models
from django.contrib.auth.models import User

class Restaurant(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.TextField()
    is_open = models.BooleanField(default=True)

    def __str__(self):
        return self.name
