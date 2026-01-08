from drf_spectacular.utils import extend_schema_field
from rest_framework import serializers
from .models import Job, JobApplication


# -------------------------
# Job serializers
# -------------------------

class JobListSerializer(serializers.ModelSerializer):
    created_by_email = serializers.EmailField(source="created_by.email", read_only=True)
    applications_count = serializers.IntegerField(source="applications.count", read_only=True)

    class Meta:
        model = Job
        fields = (
            "id",
            "title",
            "location",
            "is_remote",
            "job_type",
            "status",
            "created_by_email",
            "applications_count",
            "created_at",
            "updated_at",
        )
        read_only_fields = fields


class JobDetailSerializer(serializers.ModelSerializer):
    created_by = serializers.PrimaryKeyRelatedField(read_only=True)
    created_by_email = serializers.EmailField(source="created_by.email", read_only=True)

    class Meta:
        model = Job
        fields = (
            "id",
            "title",
            "description",
            "location",
            "is_remote",
            "job_type",
            "status",
            "created_by",
            "created_by_email",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("id", "created_by", "created_by_email", "created_at", "updated_at")


class JobCreateUpdateSerializer(serializers.ModelSerializer):
    # created_by should come from request.user in the view
    created_by = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Job
        fields = (
            "id",
            "title",
            "description",
            "location",
            "is_remote",
            "job_type",
            "status",
            "created_by",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("id", "created_by", "created_at", "updated_at")

    def create(self, validated_data):
        request = self.context.get("request")
        if request and request.user and request.user.is_authenticated:
            validated_data["created_by"] = request.user
        return super().create(validated_data)


# -------------------------
# JobApplication serializers
# -------------------------

class JobApplicationListSerializer(serializers.ModelSerializer):
    job_title = serializers.CharField(source="job.title", read_only=True)
    user_email = serializers.EmailField(source="user.email", read_only=True)
    cv_url = serializers.SerializerMethodField()

    class Meta:
        model = JobApplication
        fields = (
            "id",
            "job",
            "job_title",
            "user",
            "user_email",
            "status",
            "cv_url",
            "applied_at",
        )
        read_only_fields = fields

    @extend_schema_field(serializers.URLField(allow_null=True))
    def get_cv_url(self, obj):
        if not obj.cv:
            return None
        request = self.context.get("request")
        url = obj.cv.url
        return request.build_absolute_uri(url) if request else url


class JobApplicationDetailSerializer(serializers.ModelSerializer):
    job_title = serializers.CharField(source="job.title", read_only=True)
    user_email = serializers.EmailField(source="user.email", read_only=True)
    cv_url = serializers.SerializerMethodField()

    class Meta:
        model = JobApplication
        fields = (
            "id",
            "job",
            "job_title",
            "user",
            "user_email",
            "cv",
            "cv_url",
            "motivation",
            "status",
            "applied_at",
        )
        read_only_fields = ("id", "user", "user_email", "applied_at", "cv_url", "job_title")
    
    @extend_schema_field(serializers.URLField(allow_null=True))
    def get_cv_url(self, obj):
        if not obj.cv:
            return None
        request = self.context.get("request")
        url = obj.cv.url
        return request.build_absolute_uri(url) if request else url


class JobApplicationCreateSerializer(serializers.ModelSerializer):
    # user should come from request.user in the view
    user = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = JobApplication
        fields = (
            "id",
            "job",
            "user",
            "cv",
            "motivation",
            "status",
            "applied_at",
        )
        read_only_fields = ("id", "user", "status", "applied_at")  # status set server-side by default

    def validate_cv(self, file):
        # basic PDF validation (extension + content type when available)
        name = (file.name or "").lower()
        if not name.endswith(".pdf"):
            raise serializers.ValidationError("CV must be a PDF file.")

        content_type = getattr(file, "content_type", None)
        if content_type and content_type not in ("application/pdf", "application/x-pdf"):
            raise serializers.ValidationError("CV must be a PDF file.")

        # optional: size limit (e.g., 5MB)
        max_size = 5 * 1024 * 1024
        if file.size > max_size:
            raise serializers.ValidationError("CV file is too large (max 5MB).")

        return file

    def validate(self, attrs):
        """
        Friendly validation before DB unique constraint triggers.
        Ensures one application per (job, user).
        """
        request = self.context.get("request")
        user = getattr(request, "user", None)

        job = attrs.get("job")
        if user and user.is_authenticated and job:
            exists = JobApplication.objects.filter(job=job, user=user).exists()
            if exists:
                raise serializers.ValidationError("You already applied to this job.")
        return attrs

    def create(self, validated_data):
        request = self.context.get("request")
        if request and request.user and request.user.is_authenticated:
            validated_data["user"] = request.user
        return super().create(validated_data)


class JobApplicationStatusUpdateSerializer(serializers.ModelSerializer):
    """
    For recruiters/admins to update only the application status.
    """
    class Meta:
        model = JobApplication
        fields = ("status",)
