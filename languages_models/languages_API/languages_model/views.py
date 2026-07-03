# Create your views here.
from rest_framework import viewsets
from languages_model.models import Language   
from languages_model.serializers import LanguageSerializer
from languages_model.models import ProfessionalReference
from languages_model.serializers import ProfessionalReferenceSerializer
from languages_model.models import ResumeDownloadHistory
from languages_model.serializers import ResumeDownloadHistorySerializer
from languages_model.models import ContactSubmission
from languages_model.serializers import ContactSubmissionSerializer
from .models import ResumeSettings
from .serializers import ResumeSettingsSerializer


class ContactSubmissionViewSet(viewsets.ModelViewSet):
    queryset = ContactSubmission.objects.all().order_by('-submitted_at')
    serializer_class = ContactSubmissionSerializer


class LanguageViewSet(viewsets.ModelViewSet):
    queryset = Language.objects.all()
    serializer_class = LanguageSerializer


class ProfessionalReferenceViewSet(viewsets.ModelViewSet):
    queryset = ProfessionalReference.objects.all()
    serializer_class = ProfessionalReferenceSerializer


class ResumeDownloadHistoryViewSet(viewsets.ModelViewSet):
    queryset = ResumeDownloadHistory.objects.all().order_by('-download_date')
    serializer_class = ResumeDownloadHistorySerializer



class ResumeSettingsViewSet(viewsets.ModelViewSet):
    queryset = ResumeSettings.objects.all()
    serializer_class = ResumeSettingsSerializer

    def perform_create(self, serializer):
        # Automatically link settings to the logged-in user
        serializer.save(user=self.request.user)


