from django.contrib import admin
from .models import employee_details

admin.site.register(employee_details)
class EmployeeAdmin(admin.ModelAdmin):
    list_display=['id','full_name','email', 'department_name','designation','salary','status','password']
# Register your models here.
