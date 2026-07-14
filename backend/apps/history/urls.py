from django.urls import path

from . import views

urlpatterns = [
    path("", views.list_history, name="history-list"),
    path("<int:history_id>/", views.delete_history, name="history-delete"),
]
