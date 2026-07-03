from django.contrib import admin
from .models import Language, ProfessionalReference, ResumeDownloadHistory
from .models import ContactSubmission
from .models import ResumeSettings


# Custom admin section label
class ResumeBuilderAdminSite(admin.AdminSite):
    site_header = "Resume Builder Administration"
    site_title = "Resume Builder Admin"
    index_title = "Manage Resume Data"

# Register models under the custom admin site
resume_admin_site = ResumeBuilderAdminSite(name='resume_admin')


@admin.register(ContactSubmission, site=resume_admin_site)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'subject', 'submitted_at')
    search_fields = ('name', 'email', 'subject')
    list_filter = ('submitted_at',)


@admin.register(Language, site=resume_admin_site)
class LanguageAdmin(admin.ModelAdmin):
    list_display = ('id', 'Language', 'proficiency')
    search_fields = ('Language',)
    list_filter = ('proficiency',)

@admin.register(ProfessionalReference, site=resume_admin_site)
class ProfessionalReferenceAdmin(admin.ModelAdmin):
    list_display = ('id', 'Reference_name', 'designation', 'company_name', 'email', 'phone_number')
    search_fields = ('Reference_name', 'company_name', 'email')
    list_filter = ('designation', 'company_name')

@admin.register(ResumeDownloadHistory, site=resume_admin_site)
class ResumeDownloadHistoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'resume_version', 'download_date', 'resume_file')
    search_fields = ('resume_version',)
    list_filter = ('resume_version', 'download_date')
    ordering = ('-download_date',)   # newest downloads first  

  

@admin.register(ResumeSettings, site=resume_admin_site)
class ResumeSettingsAdmin(admin.ModelAdmin):
    list_display = ('user', 'preferred_format', 'include_contact_info', 'include_projects', 'include_experience', 'last_updated')
    list_filter = ('preferred_format', 'include_contact_info', 'include_projects', 'include_experience')




  


