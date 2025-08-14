from django.urls import path
from tasks.views import employee_tasks

urlpatterns = [
    path('employee-tasks/', employee_tasks)
]