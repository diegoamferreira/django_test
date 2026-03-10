from rest_framework import viewsets, filters
from students.models import Student
from .serializers import StudentSerializer


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    
    filter_backends = [filters.SearchFilter]
    search_fields = ["first_name", "last_name", "email"]
