from django.shortcuts import render ,redirect
from django.http import HttpResponse
from django.views import View
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.models import User
from .models import department
from employee.models import employee_details


class FirstLoginView(View):
    def get(self,request):
        return render(request,"department/firstpage.html")

# def dep_index(request):
#      # index of first page with all created department list
#      if request.method=="get":
#           return render(request,'department/home.html')
#      list_data = department.objects.all()
#      context={
#              'all_list':list_data
#             }
#      return render(request,'department/index.html',context) 
class LoginView(View):
    def get(self,request):
        return render(request,'department/login.html')
    def post(self,request):
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(
            username=username,
            password=password
        )
        if user is not None:
            login(request,user)
            return redirect('IndexView')
        return render (request,'department/login.html',{'warning':"Invalid Username and Password"})

class LogoutView(View):
    def get(self,request):
        logout(request)
        return redirect('dep_login')
    

class IndexView(View):
  
    def get(self,request):
        if request.user.is_authenticated and request.user.has_perm('department.view_department'):
               print(request.user)
               departments=department.objects.all()
               return render(request,'department/index.html',{'all_list':departments})
        return render(request,'department/login.html')

# def department_create(request):
#     #to create new department
#     if request.method == "POST":
#         name=request.POST.get('name')
#         disc=request.POST.get('disc')

#         department.objects.create(
#             department_name=name,
#             department_disc=disc
#         )
#         context={
#             'success':"Department Created"
#         }
#         return render (request,'department/home.html',context)
    
#     return render (request,'department/home.html')

class CreateDepartmentView(View):
    def get(self,request):
        if request.user.is_authenticated and request.user.has_perm('department.create_department'):
           return render(request,'department/home.html')
        departments=department.objects.all()
        return render(request,'department/index.html',{'all_list':departments})
    def post(self,request):
        name=request.POST.get('name')
        discr=request.POST.get('disc')

        department.objects.create(
            department_name=name,
            department_disc=discr
        )
        return render(request,'department/home.html',{'success':"Department created successfully"})
   

# def view_all(request):
       
#        list_data = department.objects.all()
#        print(list_data)
#        context={
#                 'all_list':list_data
#               }
#        return render(request,'department/home.html',context)



# def dep_employee(request,department_name):
#     #  to fetch all the employee of selected department
#     if request.method != "get":
#      record1=department.objects.get(department_name=department_name)
#     #  record=employee_details.objects.filter(department_name=department_name)
    
#      context={
#         #   'records':record,
#           'records':record1
#       }
#      return render(request,'department/dep_emp.html',context)
#     return render(request,'department/dep_emp.html')

class DepartmentDetailView(View):
    def get(self,request,pk):

        print(pk)
        record=department.objects.get(id=pk)
        return render(request,'department/department_detail.html',{'records':record})

class RecordDeleteView(View):
    def post(self,request,department_name):
         if request.user.is_authenticated and request.user.has_perm('department.delete_department'):
           delet=department.objects.filter(department_name=department_name)
           if delet.exists():
               delet.delete()
               return redirect('department/index.html')
        # return render(request,'department/index.html',{'msg':"Record Delete Successfully"})

class DepartmentUpdateView(View):
    def get(self,request,pk):
         if request.user.is_authenticated and request.user.has_perm('department.update_department'):
              index=department.objects.get(id=pk)
              return render(request,'department/update.html',{'indexs':index})

    def post(self,request,pk):
        name=request.POST.get('updatedname')
        disc=request.POST.get('updateddisc')
        new_record=department.objects.get(id=pk)

        new_record.department_name=name
        new_record.department_disc=disc

        new_record.save()
        return redirect('IndexView')

class EmpListView(View):
    def get(self,request,department_name):

        emp_list=employee_details.objects.filter(department_name__department_name=department_name)
        print(emp_list)
        return render(request,'department/department-emp.html',{'emp_lists':emp_list})
    
         


    

# def department_delete(request,department_name):
#      #to delete department
#      if request.method =='POST':
#           print("hello")
#           record=department.objects.filter(department_name=department_name)
#           print('record',record)
#           record.delete()
#           return redirect(request,'department/index.html')
     
     
     
    
        


# Create your views here.
