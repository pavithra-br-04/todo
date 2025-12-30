from django.db import models
from todo_app.models import User


# Create your models here.
class SampleModel(models.Model):
    
    name = models.CharField(max_length=30)
    
    task = models.CharField(max_length=100)
    
    email = models.CharField(max_length=40)