# from rest_framework import viewsets
# from .models import Resume, PersonalInfo, Summary, Skill, Education, WorkExperience, Project, Certification, Language
# from .serializers import ResumeSerializer, PersonalInfoSerializer, SummarySerializer, SkillSerializer, EducationSerializer, WorkExperienceSerializer, ProjectSerializer, CertificationSerializer, LanguageSerializer
# from rest_framework.response import Response
# from rest_framework.decorators import action
# from .utils import parse_resume

# class PersonalInfoViewSet(viewsets.ModelViewSet):
#     queryset = PersonalInfo.objects.all()
#     serializer_class = PersonalInfoSerializer

# class SummaryViewSet(viewsets.ModelViewSet):
#     queryset = Summary.objects.all()
#     serializer_class = SummarySerializer

# class SkillViewSet(viewsets.ModelViewSet):
#     queryset = Skill.objects.all()
#     serializer_class = SkillSerializer

# class EducationViewSet(viewsets.ModelViewSet):
#     queryset = Education.objects.all()
#     serializer_class = EducationSerializer

# class WorkExperienceViewSet(viewsets.ModelViewSet):
#     queryset = WorkExperience.objects.all()
#     serializer_class = WorkExperienceSerializer

# class ProjectViewSet(viewsets.ModelViewSet):
#     queryset = Project.objects.all()
#     serializer_class = ProjectSerializer

# class CertificationViewSet(viewsets.ModelViewSet):
#     queryset = Certification.objects.all()
#     serializer_class = CertificationSerializer

# class LanguageViewSet(viewsets.ModelViewSet):
#     queryset = Language.objects.all()
#     serializer_class = LanguageSerializer



# class ResumeViewSet(viewsets.ModelViewSet):
#     queryset = Resume.objects.all()
#     serializer_class = ResumeSerializer

#     @action(detail=True, methods=["post"])
#     def parse(self, request, pk=None):
#         resume = self.get_object()
#         data = parse_resume(resume.file.path)

#         # Save parsed data
#         PersonalInfo.objects.create(
#             resume=resume,
#             name=data.get("name", ""),
#             email=data.get("email", ""),
#             phone=data.get("phone", "")
#         )
#         Summary.objects.create(resume=resume, text=data.get("summary", ""))

#         for skill in data.get("skills", []):
#             Skill.objects.create(resume=resume, name=skill)

#         for edu in data.get("education", []):
#             Education.objects.create(resume=resume, institution=edu)

#         for exp in data.get("experience", []):
#             WorkExperience.objects.create(resume=resume, company=exp, role="")
        
#         return Response({"message": "Resume parsed successfully"})


from rest_framework import viewsets
from rest_framework.response import Response
from .models import Resume, PersonalInfo, Summary, Skill, Education, WorkExperience
from .serializers import ResumeSerializer
from .utils import parse_resume   # our pdfplumber + python-docx + spaCy parser

class ResumeViewSet(viewsets.ModelViewSet):
    queryset = Resume.objects.all()
    serializer_class = ResumeSerializer

    def create(self, request, *args, **kwargs):
        # Save the uploaded resume file first
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        resume = serializer.save()

        # Auto‑parse immediately after upload
        data = parse_resume(resume.file.path)

        # Save parsed data into models
        PersonalInfo.objects.create(
            resume=resume,
            name=data.get("name", ""),
            email=data.get("email", ""),
            phone=data.get("phone", "")
        )
        Summary.objects.create(resume=resume, text=data.get("summary", ""))

        for skill in data.get("skills", []):
            Skill.objects.create(resume=resume, name=skill)

        for edu in data.get("education", []):
            Education.objects.create(resume=resume, institution=edu)

        for exp in data.get("experience", []):
            WorkExperience.objects.create(resume=resume, company=exp, role="")

        return Response({
            "message": "Resume uploaded and parsed successfully",
            "resume_id": resume.id
        })
