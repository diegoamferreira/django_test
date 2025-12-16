from django import forms
from .models import Student, Course, Enrollment
from django.core.exceptions import ValidationError


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'email', 'enrollment_date', 'active']


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['name']


class EnrollmentForm(forms.ModelForm):
    class Meta:
        model = Enrollment
        fields = ['student', 'course']
    
    def clean(self):
        cleaned_data = super().clean()
        student = cleaned_data.get('student')
        course = cleaned_data.get('course')
        
        if student and course:            
            if Enrollment.objects.filter(student=student, course=course).exists():
                raise ValidationError(
                    f'The student {student} is already enrolled in the course {course}.'
                )
        
        return cleaned_data
