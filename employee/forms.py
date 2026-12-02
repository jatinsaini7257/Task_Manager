from django import forms
from .models import employee_details

class EmployeeForm(forms.ModelForm):
    class Meta:
        model=employee_details
        fields=['full_name', 'email', 'department_name', 'designation', 'salary', 'status', 'password']
        widgets={
             'full_name':forms.TextInput(attrs={'class':'myform'}),
             'email':forms.EmailInput(attrs={'class':'myform'}),
             'department_name':forms.Select(attrs={'class':'myform'}),
             'designation':forms.TextInput(attrs={'class':'myform'}),
             'salary':forms.NumberInput(attrs={'class':'myform'}),
             'status':forms.TextInput(attrs={'class':'myform'}),
             'password':forms.PasswordInput(attrs={'class':'myform'}),
        }

class EmployeeUpdateForm(forms.ModelForm):
     class Meta:
            model=employee_details
            fields=['full_name', 'email', 'department_name', 'designation', 'salary', 'status']
            widgets={
                          'full_name':forms.TextInput(attrs={'class':'myform'}),
                          'email':forms.EmailInput(attrs={'class':'myform'}),
                          'department_name':forms.Select(attrs={'class':'myform'}),
                          'designation':forms.TextInput(attrs={'class':'myform'}),
                          'salary':forms.NumberInput(attrs={'class':'myform'}),
                          'status':forms.TextInput(attrs={'class':'myform'}),
                     }
    
