from django.urls import path
from .views import CreateTaskView, TaskDetailView, TaskUpdateView

urlpatterns = [
    path('create/',CreateTaskView.as_view(),name='task'),
    path('details/<str:tittle>/',TaskDetailView.as_view(),name='Details'),
    path('update/<str:tittle>/',TaskUpdateView.as_view(),name='update'),
   
]
