from django.shortcuts import render, get_object_or_404
from .models import Employee, Task

def employee_tasks(request, employee_id):
    employee = get_object_or_404(Employee, id=employee_id)
    tasks = Task.objects.filter(assigned_to=employee)
    return render(request, 'tasks/employee_tasks.html', {'employee': employee, 'tasks': tasks})
