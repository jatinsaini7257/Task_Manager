from django.shortcuts import render, redirect
from task.models import Tasks
from django.contrib.auth import logout, login, authenticate
from employee.models import employee_details
from django.views import View

class EmployeeLoginView(View):
     def get(self,request):
          
          return render(request,'employeeprofile/employee-login.html')
     def post(self,request):
          email=request.POST.get('email')
          password=request.POST.get('password')
          user= authenticate(request,username=email,password=password)
          
          if user is not None:
                   
                    login(request,user)
                    info=employee_details.objects.get(email=email)
                    task=Tasks.objects.filter(assigned_to=info.id)
                    other=employee_details.objects.filter(department_name=info.department_name)
                    context={
                             'infos':info , 
                             'tasks':task ,
                             'others':other
                    }
                    return render (request,'employeeprofile/department-data.html',context)
          return render (request,'employeeprofile/employee-login.html',{'warning':"Incorrect username & Password"})
  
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
