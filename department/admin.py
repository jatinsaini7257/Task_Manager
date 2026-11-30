from django.contrib import admin
from .models import department

admin.site.register(department)
class departmentadmin(admin.ModelAdmin):
    list_display=['department_name','department_disc']

# Register your models here.
