from django import forms
from .models import Tasks

class TasksForm(forms.ModelForm):
    class Meta():
        model=Tasks
        fields=['tittle', 'discription', 'assigned_to', 'created_by', 'status', 'priority', 'due_date']
        widgets={
            'due_date':forms.DateTimeInput(attrs={'type':'datetime-local'})
        }

class UpdateTaskForm(forms.ModelForm):
    class Meta():
        model=Tasks
        fields=['discription', 'status', 'priority']