from django.contrib import admin
from .models import Tasks

admin.site.register(Tasks)
class TaskAdmin(admin.ModelAdmin):
    list_display=['title','discription','assigned_to','created_by']

# Register your models here.
