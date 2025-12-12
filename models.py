from django.db import models
from datetime import datetime

class contact(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(default=datetime.now, blank=True)

    def __str__(self):
        return self.name
    



class signup(models.Model):
    fullname = models.CharField(max_length=50)
    username = models.CharField(max_length=50, unique=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)  # hashed password
    created_at = models.DateTimeField(default=datetime.now, blank=True)

    def __str__(self):
        return self.fullname

    
    

