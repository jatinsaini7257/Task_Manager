from django.urls import path
from .views import FirstLoginView,LoginView, LoginView, IndexView, CreateDepartmentView, DepartmentDetailView, RecordDeleteView, DepartmentUpdateView, EmpListView
from . import views

urlpatterns = [
    path('',FirstLoginView.as_view(),name='login'),
    path('departmenrlogin/',LoginView.as_view(),name='dep_login'),
    path('departmenrlogout/',LoginView.as_view(),name='dep_logout'),
    path('dephome/',IndexView.as_view(),name='IndexView'),
    path('department/',CreateDepartmentView.as_view(),name='department_create'),
    # path('department/',views.department_create,name='department_create'),
    # path('<str:department_name>/',views.dep_employee,name='dep_employee'),
    # path('view_all/',DepartmentListView.as_view(),name='view_all'),
     path('update/<int:pk>/',DepartmentUpdateView.as_view(),name='update'),
    path('department/<int:pk>/',DepartmentDetailView.as_view(),name='dep_employee'),
    path('delete/<str:department_name>/',RecordDeleteView.as_view(),name='delete'),
    path('view/<str:department_name>/',EmpListView.as_view(),name='emplist'),
   
    # path('view_all/',views.view_all,name='view_all'),
    # path('<str:department_name\>/',views.department_delete,name='department_delete'),
    
]
