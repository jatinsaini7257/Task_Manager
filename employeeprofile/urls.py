from django.urls import path
from .views import EmployeeLoginView,LogoutView, DepartmentProfileView, OtherProfileView

urlpatterns = [
    path('employeelogin/',EmployeeLoginView.as_view(),name='employeelogin'),
    path('employeelogout/',LogoutView.as_view(),name='emp_logout'),
    path('profile/',DepartmentProfileView.as_view(),name="profile"),
    path('employee/<int:pk>/',OtherProfileView.as_view(),name="OtherProfile"),
]
