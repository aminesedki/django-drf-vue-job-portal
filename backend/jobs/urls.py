from django.urls import path
from . import views

app_name = "jobs"

urlpatterns = [
    # Jobs
    path("", views.JobListView.as_view(), name="job-list"),
    path("create/", views.JobCreateView.as_view(), name="job-create"),
    path("<int:pk>/", views.JobDetailView.as_view(), name="job-detail"),
    path("<int:pk>/update/", views.JobUpdateView.as_view(), name="job-update"),
    path("<int:pk>/delete/", views.JobDeleteView.as_view(), name="job-delete"),

    # Applications
    path("applications/", views.JobApplicationListView.as_view(), name="application-list"),
    path("applications/create/", views.JobApplicationCreateView.as_view(), name="application-create"),
    path("applications/<int:pk>/", views.JobApplicationDetailView.as_view(), name="application-detail"),
    path("applications/<int:pk>/status/", views.JobApplicationStatusUpdateView.as_view(), name="application-status"),
    path("applications/<int:pk>/delete/", views.JobApplicationDeleteView.as_view(), name="application-delete"),
]