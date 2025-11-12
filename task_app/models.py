from django.db import models
from todo_app.models import User

# Create your models here.
class Todo(models.Model):
    priority_choices=[('high','high'),
                      ('low','low')]
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    task=models.CharField(max_length=100)
    priority=models.CharField(max_length=50,choices=priority_choices)
    created_date=models.DateTimeField(auto_now_add=True)
    is_completed=models.BooleanField(default=False)