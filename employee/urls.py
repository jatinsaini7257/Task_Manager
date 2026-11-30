from django.urls import path
from .views import AllView, CreateEmployeeView, SearchView, EmployeeDetailView, DeleteEmployeeView, UpdateEmployeeView, TaskListView
urlpatterns = [
    path('employees/',AllView.as_view(),name='employees'),
    path('create/',CreateEmployeeView.as_view(),name='CreateEmployee'),
    path('search/',SearchView.as_view(),name='Emp_search'),
    path('employee/<int:pk>/',EmployeeDetailView.as_view(),name='Emp_details'),
    path('delete/<int:pk>/',DeleteEmployeeView.as_view(),name='Emp_delete'),
    path('update/<int:pk>',UpdateEmployeeView.as_view(),name='Emp_update'),
    path('task/<int:pk>/<str:status>/',TaskListView.as_view(),name='Emp_task')
]
