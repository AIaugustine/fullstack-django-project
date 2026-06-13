from django.urls import path
from . import views

app_name = 'agents'

urlpatterns = [ 
    path("", views.agents_list, name="agents_list"),
    path("apply/", views.apply_to_become_agent, name="apply_to_become_agent"),
    path("applications/", views.application_review_list, name="application_review_list"),
    path("applications/<int:pk>/approve/", views.approve_application, name="approve_application"),
    path("applications/<int:pk>/reject/", views.reject_application, name="reject_application"),
]