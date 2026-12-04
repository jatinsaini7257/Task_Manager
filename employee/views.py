from django.shortcuts import render, redirect
from .models import employee_details
from .forms import EmployeeForm ,EmployeeUpdateForm
from django.views import View
from django.contrib.auth import login
from task.models import Tasks
from django.contrib.auth.models import User

     

class CreateEmployeeView(View):
   
    def post(self,request):
        if request.method =="POST":
            form=EmployeeForm(request.POST)
            if form.is_valid():
                
                employee=form.save(commit=False)
                user= User.objects.create_user(
                     username=employee.email,
                     password=employee.password
                )
                employee.user=user
                employee.save()
                return redirect('employees')
            print(form.errors)
            return render(request,'employee/home.html',{'msg':"Employee Details Are Not Fill Correctly "})
    def get(self,request):
           if request.user.is_authenticated and request.user.has_perm('employee.create_employee_details'):  
               form=EmployeeForm()
               return render(request,'employee/home.html',{'forms':form})
  
class SearchView(View):
     def post(self,request):
          fnd=request.POST.get('search')
          find=employee_details.objects.filter(full_name=fnd) 
          return render(request,'employee/search.html',{'finds':find})


class AllView(View):
     def get(self,request):
        if request.user.is_authenticated and request.user.has_perm('employee.view_employee_details'):  
          all_list=employee_details.objects.all()
          return render(request,'employee/index.html',{'data':all_list})

# class TaskListView(View):
#      def get(self,request,full_name):
#           task=Tasks.objects.filter(assigned_to=full_name)
#           return render(request,'employee/employee-details.html',{'tasks':task})


class EmployeeDetailView(View):
     def get(self,request,pk):
          
          detail=employee_details.objects.filter(id = pk).first()
          task=Tasks.objects.filter(assigned_to=pk)
          context={
               'details':detail,
               'tasks':task
               }
          return render(request,'employee/employee-detail.html',context)

class TaskListView(View):
     def get(self,request,status,pk):
       task=Tasks.objects.filter(status=status,assigned_to=pk)  
       return render(request,'employee/tasks.html',{'tasks':task})


class DeleteEmployeeView(View):
    def post(self,request,pk):
         if request.user.is_authenticated and request.user.has_perm('employee.delete_employee_details'):
             delet=employee_details.objects.filter(id=pk).first()
             delet.delete()
             return redirect('employees')

class UpdateEmployeeView(View):
     def get(self,request,pk):
        if request.user.is_authenticated and request.user.has_perm('employee.update_employee_details'):
          form=EmployeeUpdateForm()
          return render(request,'employee/update.html',{'forms':form})
     def post(self,request,pk):
          updated=employee_details.objects.filter(id=pk).first()
          form=EmployeeUpdateForm(request.POST,instance=updated)
          if form.is_valid():
               form.save()
               return redirect('employees')
          return render(request,'employee/update.html',{'msg':"Please Enter correct data"})
          
     
         
     
          
              
     
          

    

# department=employee_details()
# def create_employee(request):
#     if request.method =='POST':
#         department.full_name=request.POST.get('full_name')
#         department.email=request.POST.get('email')
#         department.department_name=request.POST.get('department')
#         department.designation=request.POST.get('designation')
#         department.salary=request.POST.get('salary')
#         department.status=request.POST.get('status')

#         department.save()

#         # employee_details.objects.create(
#         #     full_name=name,
#         #     email=email,
#         #     department_name=department,
#         #     designation=designation,
#         #     salary=salary,
#         #     status=status
#         # )
#         return render(request,'employee/home.html',{'msg':"Successfully Created"})
#     return render(request,'employee/home.html')


# Create your views here.
