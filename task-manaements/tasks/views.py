from django.shortcuts import render, redirect
from django.http import HttpResponse
from tasks.forms import TaskForm, TaskModelForm, TaskDetailModelForm
from tasks.models import Employee, Task, TaskDetail, Project
from datetime import date
from django.db.models import Q, Max, Min, Avg, Count
from django.contrib import messages

def test(request):
    context = {
        "names":['rakib', 'khan', 'sakib', 'raton', 'tamim khan'],
        "age":33
    }
    return render(request, "test.html", context);


def managers_dashboard(request):
    type = request.GET.get('type', 'all')
    # print(request.GET)
    # print(type)

    # tasks = Task.objects.select_related('details').refetch_related('assigned_to').all()

    """ getting task count """
    # total_task = tasks.count()
    # completed_task = Task.objects.filter(status = "COMPLETED").count()
    # in_progress_task = Task.objects.filter(status = "IN_PROGRESS").count()
    # pending_task = Task.objects.filter(status = "PENDING").count()

    # context = {
    #     "tasks": tasks,
    #     "total_task": total_task,
    #     "completed_task": completed_task,
    #     "pending_task": pending_task,
    #     "in_progress_task": in_progress_task

    # }

    counts = Task.objects.aggregate(
        totla = Count('id'),
        completed = Count('id', filter = Q(status = 'COMPLETED')),
        in_progress = Count('id', filter = Q(status = 'IN_PROGRESS')),
        pending = Count('id', filter = Q(status = 'PENDING'))
    )

    # Retriving task data

    base_query = Task.objects.select_related('details').refetch_related('assigned_to').all()
    
    if type == 'completed':
        tasks = base_query.filter(status = 'COMPLETED')
    if type == 'in_progress':
        tasks = base_query.filter(status = 'IN_PROGRESS')
    if type == 'pending':
        tasks = base_query.filter(status = 'PENDING')
    if type == 'all':
        tasks = base_query.all()


    context = {
        "tasks": tasks,
        "counts": counts
    }

    return render(request, "dashboard/m_d.html", context);

def user_dashboard(request):
    return render(request, "dashboard/u_d.html", context)

"""
CRUD
C = CREATE
R = READ
U = UPDATE
D = DELETE

"""



def create_forms(request):
    # employees = Employee.objects.all()

    # form = TaskForm(employees = {"name": "John", "id": 1})
    # form = TaskForm(employees = employees)
    # form = TaskModelForm()

    task_form = TaskModelForm()
    task_detail_form = TaskDetailModelForm()

    if request.method == "POST":
        # form = TaskForm(request.POST, employees = employees)
        # form = TaskForm(request.POST)

        # form = TaskModelForm(request.POST)

        task_form = TaskModelForm(request.POST)
        task_detail_form = TaskDetailModelForm(request.POST)

        # if form.is_valid():
        #     """ For Model Form Data """
        #     # print(form)
        #     form.save()

        #     return render(request, 'task_form.html', {"form": form, "massage": "task added successfully"})
  
        if task_form.is_valid() and task_detail_form:
            """ For Model Form Data """
            task = task_form.save()
            task_detail = task_detail_form.save()
            task_detail.task = task
            task_detail.save()

            # return render(request, 'task_form.html', {"form": form, "massage": "task added successfully"})

            messages.success(request, "Task Created Successfully")
            return redirect('create-task')

            ''' For Django Form Data '''
            # # print(form.cleaned_data)
            # data = form.cleaned_data
            # title = data.get('title')
            # description = data.get('description')
            # due_date = data.get('due_date')
            # assigned_to = data.get('assigned_to')

            # task = Task.objects.create(
            #     title = title, description = description, due_date = due_date
            # )

            # # Assign employee to tasks
            # for emp_id in assigned_to:
            #     employee = Employee.objects.get(id = emp_id)
            #     task.assigned_to.add(employee)
            
            # return HttpResponse("Task Added successfully")
    
    
    # context = {"form", form}
    context = {"task_form": task_form, "task_detail_form": task_detail_form}

    return render(request, "task_form.html", context);


def update_task(request, id):
    task = Task.objects.get(id = id)
    task_form = TaskModelForm(instance = task)

    if task.details:
        task_detail_form = TaskDetailModelForm(instance = task.details)

    if request.method == "POST":

        task_form = TaskModelForm(request.POST, instance = task)
        task_detail_form = TaskDetailModelForm(request.POST, instance = task.details)

        if task_form.is_valid() and task_detail_form:
            """ For Model Form Data """
            task = task_form.save()
            task_detail = task_detail_form.save(commit = False)
            task_detail.task = task
            task_detail.save()

            messages.success(request, "Task update Successfully")
            return redirect('update-task', id)
           
    context = {"task_form": task_form, "task_detail_form": task_detail_form}

    return render(request, "task_form.html", context);


def delete_task(request, id):
    if request.method == 'POST':
        task = Task.objects.get(id = id)
        task.delete()

        messages.success(request, 'Task Deleted Successfully')
        return redirect('manager-deshboard')
    else:
        messages.error(request, 'Somnthing went wrong')
        return redirect('manager-deshboard')


# def view_task(request):
#     # retrive all data from tasks nodel
#     tasks = Task.objects.all()
#     # return render(request, "show_task.html", {"tasks": tasks})

#     # retrive a specific task
#     # task_3 = Task.objects.get(id = 1)
#     # task_3 = Task.objects.get(title = "jdklf jfdkla dfjkd sajkfl htl")
#     task_3 = Task.objects.get(pk = 1)

#     #Fetch the first task
#     first_task = Task.objects.first()
#     return render(request, "show_task.html", {"tasks": tasks, "task3": task_3, "frist_task": first_task})


# def view_task(request):
#     # Show the tasks that are completed
#     # tasks = Task.objects.filter(status = "COMPLETED")

#     # Show the task which due date is today
#     # tasks = Task.objects.filter(due_date = date.today())

#     # Show the task whose priority is not low
#     # tasks = TaskDetail.objects.exclude(priority = "H")

#     """ Show the task that contain word 'paper' and status Pending """
#     # tasks = Task.objects.filter(title__icontains = "c", status = "PENDING")

#     """ Show the task which are pending or in-progress """
#     # tasks = Task.objects.filter (Q(status = "PENDING"), | Q(status = "IN_PENDING"))
    
#     # tasks = Task.objects.filter(status = "KDJFKSAI").exists()
#     tasks = Task.objects.filter(status = "PENDING").exists()

#     return render(request, "show_task.html", {"tasks": tasks})


# def view_task(request):
#     # select_related (ForeignKey, OneToOneField)

#     # tasks = Task.objects.all()
#     # tasks = Task.objects.select_related('details').all()
#     # tasks = TaskDetail.objects.select_related('task').all()
#     # tasks = Task.objects.select_related('project').all()
#     # tasks = Project.objects.select_related('task_set').all()

#     """ prefetch_related (reverse ForeignKey, ManyToMany) """
#     # tasks = Project.objects.prefetch_related('task_set').all()
#     tasks = Task.objects.prefetch_related('assigned_to').all()

#     return render(request, "show_task.html", {"tasks": tasks})


def view_task(request):
    # task_count = Task.objects.aggregate(num_task = Count('task'))
    task_count = Task.objects.aggregate(num_task = Count('task')).order_by('num_task')

    return render(request, "show_task.html", {"project": projects})



# def managers_dashboard(request):
#     return render(request, "dashboard/u_d.html");
    

# def managers_dashboard(request):
#     return render(request, "dashboard_project.html");
#     # return render(request, "dashboard.html");

# Create your views here.

# def home(request):
#     return HttpResponse("Welcome to the task menagement system");

# def contact(request):
#     return HttpResponse("This is contact page");

# def contact(request):
#     return HttpResponse("<h1 style = 'color: red'>This is contact page</h1>");

# def show_task(request):
#     return HttpResponse("This is show tasks");

# def show_specific_task(request, id):
#     print("id", id);
#     print("id type:", type(id));
#     return HttpResponse(f"This is specific task page: {id}");