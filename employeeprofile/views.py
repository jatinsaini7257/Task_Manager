from django.shortcuts import render, redirect
from task.models import Tasks
from django.contrib.auth import logout
from employee.models import employee_details
from django.views import View

class EmployeeLoginView(View):
     def get(self,request):
          return render(request,'employeeprofile/employee-login.html')
     def post(self,request):
          username=request.POST.get('username')
          password=request.POST.get('password')
          
          if employee_details.objects.filter(full_name=username):
               if employee_details.objects.filter(password=password):
                    info=employee_details.objects.get(full_name=username)
                    task=Tasks.objects.filter(assigned_to=info.id)
                    other=employee_details.objects.filter(department_name=info.department_name)
                    print(info.id)
                    context={
                             'infos':info , 
                             'tasks':task ,
                             'others':other
                    }
                    return render (request,'employeeprofile/department-data.html',context)
               return render(request,'employeeprofile/employee-login.html',{'warning':"Incorrect password"})
          return render (request,'employeeprofile/employee-login.html',{'warning':"Incorrect username"})

class LogoutView(View):
    def get(self,request):
        logout(request)
        return redirect('employeelogin')
    
class DepartmentProfileView(View):
    def get(self,request):
        return render(request,'employeeprofile/department-data.html')

class OtherProfileView(View):
    def get(self,request,pk):
        empl=employee_details.objects.filter(id=pk).first()
        task=Tasks.objects.filter(assigned_to=pk,status='approved')
        context={
            'employee':empl ,
            'tasks':task
        }
        return render(request,'employeeprofile/other-profile.html',context)
# Create your views here.
