from django.shortcuts import render, redirect
from .models import Tasks
from employee.models import employee_details
from .forms import TasksForm, UpdateTaskForm
from django.views import View

class CreateTaskView(View):
    def get(self,request):
      
        form=TasksForm()
        return render(request,'task/home.html',{'form':form})
    def post(self,request):
        form=TasksForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request,'task/home.html')
        print(form.errors)
        return render(request,'task/home.html',{'msg':"Task not created "})

class TaskDetailView(View):
    def get(self,request,tittle):
        record=Tasks.objects.filter(tittle=tittle).first()
        return render(request,'task/task_detail.html',{'records':record})   
    
class TaskUpdateView(View):
    def get(self,request,tittle):
        title=Tasks.objects.filter(tittle=tittle).first()
        form=UpdateTaskForm()
        return render(request,'task/update.html',{'form':form, 'titles':title})
    def post(self,request,tittle):
        update=Tasks.objects.filter(tittle=tittle).first()
        form=UpdateTaskForm(request.POST, instance=update)
        if form.is_valid():
            form.save()
            return redirect('employees')
        return render(request,'task/update.html',{'form':form})
    

# Create your views here.
