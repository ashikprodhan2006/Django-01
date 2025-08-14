from django.urls import path
from tasks.views import show_task, show_specific_task



urlpatterns = [
    path("show-task/", show_task),
    # path('show-tasks/<id>/', show_specific_task),
    path('show-tasks/<int:id>/', show_specific_task),
]
