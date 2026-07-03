from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import LanguageViewSet, ProfessionalReferenceViewSet, ResumeDownloadHistoryViewSet
from .views import ContactSubmissionViewSet
from .views import ResumeSettingsViewSet



router = DefaultRouter()
router.register(r'Language', LanguageViewSet)
router.register(r'references', ProfessionalReferenceViewSet)
router.register(r'download-history', ResumeDownloadHistoryViewSet)
router.register(r'contact', ContactSubmissionViewSet)
router.register(r'resume-settings', ResumeSettingsViewSet)

urlpatterns = [
    path('', include(router.urls)),
]








