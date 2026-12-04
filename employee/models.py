from django.db import models
from department.models import department
from django.contrib.auth.models import User

class employee_details(models.Model):
   
    id=models.AutoField(primary_key=True,unique=True)
    full_name=models.CharField(max_length=15)
    email=models.EmailField(unique=True,max_length=25)
    department_name=models.ForeignKey(department, on_delete=models.CASCADE)
    designation=models.CharField(max_length=20)
    joining_date=models.DateField(auto_now=False, auto_now_add=True) 
    salary=models.IntegerField()
    status=models.CharField()
    password=models.CharField()
    user=models.OneToOneField(User, on_delete=models.CASCADE, null=False)
    created_at=models.DateField(auto_now_add=True)
    updated_at=models.DateField(auto_now_add=True)


    def __str__(self):
        return self.full_name



# Create your models here.
