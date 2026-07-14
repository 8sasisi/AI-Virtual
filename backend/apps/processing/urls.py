from django.urls import path

from . import views

urlpatterns = [
    path("generate/", views.start_generation, name="start-generation"),
    path("status/<int:task_id>/", views.get_task_status, name="task-status"),
]
