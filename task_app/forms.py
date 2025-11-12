from django import forms 
from task_app.models import Todo

class TodoForm(forms.ModelForm):
    
    class Meta:
        
        model=Todo
        
        fields=['task','priority','is_completed']
