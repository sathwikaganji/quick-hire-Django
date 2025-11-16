from django.db.models import Q
from django.contrib.auth import get_user_model
from rest_framework import generics, viewsets, status
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated

from .models import Job, Application
from .serializers import (
    RegisterSerializer, UserSerializer,
    JobSerializer, ApplicationSerializer
)
from .permissions import IsEmployer, IsApplicant

User = get_user_model()


# -------- AUTH / REGISTER ---------

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


# -------- JOBS ---------

class JobViewSet(viewsets.ModelViewSet):
    queryset = Job.objects.all().order_by('-created_at')
    serializer_class = JobSerializer

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [IsAuthenticated()]
        # create/update/delete only for employers
        return [IsAuthenticated(), IsEmployer()]

    def perform_create(self, serializer):
        serializer.save(posted_by=self.request.user)

    def get_queryset(self):
        qs = super().get_queryset()

        search = self.request.query_params.get('search')
        title = self.request.query_params.get('title')
        location = self.request.query_params.get('location')

        if search:
            qs = qs.filter(
                Q(title__icontains=search) |
                Q(location__icontains=search)
            )
        if title:
            qs = qs.filter(title__icontains=title)
        if location:
            qs = qs.filter(location__icontains=location)

        return qs

    @action(detail=True, methods=['get'], permission_classes=[IsAuthenticated, IsEmployer])
    def applicants(self, request, pk=None):
        """
        Employers can view all applicants for their job:
        GET /api/jobs/{id}/applicants/
        """
        job = self.get_object()
        if job.posted_by != request.user:
            return Response(
                {"detail": "You are not the owner of this job."},
                status=status.HTTP_403_FORBIDDEN
            )

        apps = job.applications.select_related('applicant')
        serializer = ApplicationSerializer(apps, many=True)
        return Response(serializer.data)
        

# -------- APPLICATIONS ---------

class ApplyView(generics.CreateAPIView):
    queryset = Application.objects.all()
    serializer_class = ApplicationSerializer
    permission_classes = [IsAuthenticated, IsApplicant]

    def create(self, request, *args, **kwargs):
        job_id = request.data.get('job')
        resume_link = request.data.get('resume_link')

        if not job_id or not resume_link:
            return Response(
                {'detail': 'job and resume_link are required.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # prevent duplicate applications for same job
        if Application.objects.filter(job_id=job_id, applicant=request.user).exists():
            return Response(
                {'detail': 'You have already applied to this job.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = self.get_serializer(data={
            'job': job_id,
            'resume_link': resume_link
        })
        serializer.is_valid(raise_exception=True)
        serializer.save(applicant=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class MyApplicationsView(generics.ListAPIView):
    serializer_class = ApplicationSerializer
    permission_classes = [IsAuthenticated, IsApplicant]

    def get_queryset(self):
        return Application.objects.filter(applicant=self.request.user).select_related('job')
