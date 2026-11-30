from django.db import models

class department(models.Model):
    department_name=models.CharField(max_length=15 , null=False)
    department_disc=models.TextField()
    created_at=models.DateField(auto_now_add=True)
    updated_at=models.DateField(auto_now_add=True)

    def __str__(self):
        return self.department_name

    
# Create your models here.
