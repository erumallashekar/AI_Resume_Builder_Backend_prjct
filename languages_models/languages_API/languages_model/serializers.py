from rest_framework import serializers
from languages_model.models import Language
from languages_model.models import ProfessionalReference
from languages_model.models import ResumeDownloadHistory
from languages_model.models import ContactSubmission
from .models import ResumeSettings


class ContactSubmissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactSubmission
        fields = '__all__'



class LanguageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Language
        fields = '__all__'

    def validate_name(self, value):
        if len(value) < 2:
            raise serializers.ValidationError("Language name must be at least 2 characters long.")
        return value

class ProfessionalReferenceSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProfessionalReference
        fields = '__all__'

    def validate_phone_number(self, value):
        if not value.isdigit():
            raise serializers.ValidationError("Phone number must contain only digits.")
        if len(value) < 7:
            raise serializers.ValidationError("Phone number must be at least 7 digits long.")
        return value


class ResumeDownloadHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ResumeDownloadHistory
        fields = '__all__'
        read_only_fields = ('resume_version', 'download_date')



class ResumeSettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResumeSettings
        fields = '__all__'
        read_only_fields = ('last_updated', 'user')




