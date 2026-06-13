from django.urls import path
from . import views

app_name = "properties"

urlpatterns = [
    path("", views.property_list, name="property_list"),
    path("create/", views.create_property, name="create_property"),
    path("edit/<int:pk>/", views.edit_property, name="edit_property"),
    path("delete/<int:pk>/", views.delete_property, name="delete_property"),
    path("property/<int:pk>/", views.property_detail, name="property_detail"),
]