from django.db import models
from django.core.exceptions import ValidationError
from django.db import models
from django.contrib.auth.models import User

class ContactSubmission(models.Model):
    name = models.CharField(max_length=100)              
    email = models.EmailField()                          
    subject = models.CharField(max_length=200)           
    message = models.TextField()                         
    submitted_at = models.DateTimeField(auto_now_add=True)  

    def __str__(self):
        return f"{self.name} - {self.subject}"


class Language(models.Model):
    PROFICIENCY_CHOICES = [
        ('Beginner', 'Beginner'),
        ('Intermediate', 'Intermediate'),
        ('Advanced', 'Advanced'),
        ('Native', 'Native'),
    ]

    Language = models.CharField(max_length=100)
    proficiency = models.CharField(max_length=20, choices=PROFICIENCY_CHOICES)

    def __str__(self):
        return f"{self.Language} ({self.proficiency})"

class ProfessionalReference(models.Model):
    Reference_name = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    company_name = models.CharField(max_length=150)
    email = models.EmailField()
    phone_number = models.CharField(max_length=15)

    def __str__(self):
        return f"{self.Reference_name} - {self.company_name}"



def validate_resume_file(value):
    # Restrict allowed file types
    valid_extensions = ['.pdf', '.doc', '.docx']
    import os
    ext = os.path.splitext(value.name)[1].lower()
    if ext not in valid_extensions:
        raise ValidationError("Only PDF, DOC, and DOCX files are allowed.")

class ResumeDownloadHistory(models.Model):
    resume_file = models.FileField(
        upload_to='resumes/',
        validators=[validate_resume_file],   # custom validator
        null=True, blank=True                # old rows remain valid
    )
    download_date = models.DateTimeField(auto_now_add=True)
    resume_version = models.PositiveIntegerField(editable=False)

    def save(self, *args, **kwargs):
        # Auto-increment resume_version
        if not self.resume_version:
            last_record = ResumeDownloadHistory.objects.order_by('-resume_version').first()
            self.resume_version = (last_record.resume_version + 1) if last_record else 1
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Resume v{self.resume_version} downloaded on {self.download_date}"


class ResumeSettings(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="resume_settings")
    preferred_format = models.CharField(
        max_length=10,
        choices=[('pdf', 'PDF'), ('docx', 'DOCX')],
        default='pdf'
    )
    include_contact_info = models.BooleanField(default=True)
    include_projects = models.BooleanField(default=True)
    include_experience = models.BooleanField(default=True)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username}'s Resume Settings"
