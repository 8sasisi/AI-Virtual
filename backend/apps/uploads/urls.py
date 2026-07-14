from django.urls import path

from . import views

urlpatterns = [
    path("model/", views.upload_model, name="upload-model"),
    path("clothing/", views.upload_clothing, name="upload-clothing"),
]
