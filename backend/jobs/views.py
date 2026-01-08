from rest_framework import generics, permissions, status
from rest_framework.response import Response

from .models import Job, JobApplication
from .serializers import (
    JobListSerializer,
    JobDetailSerializer,
    JobCreateUpdateSerializer,
    JobApplicationListSerializer,
    JobApplicationDetailSerializer,
    JobApplicationCreateSerializer,
    JobApplicationStatusUpdateSerializer,
)
from .permissions import IsAdminRole


# -------------------------
# Jobs
# -------------------------

class JobListView(generics.ListAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = JobListSerializer

    def get_queryset(self):
        qs = Job.objects.select_related("created_by").all()
        if getattr(self.request.user, "role", None) == "ADMIN":
            return qs
        return qs.filter(status=Job.Status.PUBLISHED)


class JobCreateView(generics.CreateAPIView):
    permission_classes = [permissions.IsAuthenticated, IsAdminRole]
    serializer_class = JobCreateUpdateSerializer

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class JobDetailView(generics.RetrieveAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = JobDetailSerializer

    def get_queryset(self):
        qs = Job.objects.select_related("created_by").all()
        if getattr(self.request.user, "role", None) == "ADMIN":
            return qs
        return qs.filter(status=Job.Status.PUBLISHED)


class JobUpdateView(generics.UpdateAPIView):
    permission_classes = [permissions.IsAuthenticated, IsAdminRole]
    serializer_class = JobCreateUpdateSerializer
    queryset = Job.objects.all()


class JobDeleteView(generics.DestroyAPIView):
    permission_classes = [permissions.IsAuthenticated, IsAdminRole]
    queryset = Job.objects.all()
    serializer_class = JobDetailSerializer


# -------------------------
# Applications
# -------------------------

class JobApplicationListView(generics.ListAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = JobApplicationListSerializer

    def get_queryset(self):
        qs = JobApplication.objects.select_related("job", "user").all()
        if getattr(self.request.user, "role", None) == "ADMIN":
            return qs
        return qs.filter(user=self.request.user)


class JobApplicationCreateView(generics.CreateAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = JobApplicationCreateSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class JobApplicationDetailView(generics.RetrieveAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = JobApplicationDetailSerializer

    def get_queryset(self):
        qs = JobApplication.objects.select_related("job", "user").all()
        if getattr(self.request.user, "role", None) == "ADMIN":
            return qs
        return qs.filter(user=self.request.user)


class JobApplicationStatusUpdateView(generics.UpdateAPIView):
    """
    PATCH /api/applications/<id>/status/
    body: {"status": "REVIEWED"}
    """
    permission_classes = [permissions.IsAuthenticated, IsAdminRole]
    serializer_class = JobApplicationStatusUpdateSerializer
    queryset = JobApplication.objects.all()

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)


class JobApplicationDeleteView(generics.DestroyAPIView):
    permission_classes = [permissions.IsAuthenticated]
    queryset = JobApplication.objects.all()
    serializer_class = JobApplicationDetailSerializer
