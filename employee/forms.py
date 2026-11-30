from django import forms
from .models import employee_details

class EmployeeForm(forms.ModelForm):
    class Meta:
        model=employee_details
        fields=['full_name', 'email', 'department_name', 'designation', 'salary', 'status']

class EmployeeUpdateForm(forms.ModelForm):
     class Meta:
            model=employee_details
            fields=['full_name', 'email', 'department_name', 'designation', 'salary', 'status']
    
