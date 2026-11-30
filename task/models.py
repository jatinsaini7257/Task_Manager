from django.db import models
from employee.models import employee_details

class Tasks(models.Model):
    TASK_PRIORITY=[
        ('low','LOW'),
        ('medium','MEDIUM'),
        ('high','HIGH')
    ]

    TASK_STATUS=[
        ('approved','APPROVED'),
        ('submitted','SUBMITTED'),
        ('pending','PENDING')
    ]
    tittle=models.CharField(max_length=50)
    discription=models.TextField()
    assigned_to=models.ForeignKey(employee_details, on_delete=models.CASCADE)
    created_by=models.CharField(max_length=50)
    status=models.CharField(choices=TASK_STATUS)
    priority=models.CharField(choices=TASK_PRIORITY , default='high')
    due_date=models.DateTimeField()
    created_at=models.DateField(auto_now_add=True)


# Create your models here.
