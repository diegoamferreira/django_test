from django.urls import reverse_lazy
from django import forms
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from rest_framework import viewsets
from .models import Student, Enrollment
from .forms import StudentForm
from .serializers import StudentSerializer, EnrollmentSerializer
from .forms import StudentForm, EnrollmentForm


class StudentListView(ListView):
    model = Student
    context_object_name = 'students'


class StudentDetailView(DetailView):
    model = Student
    context_object_name = 'student'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['enrollments'] = self.object.enrollments.all()
        return context


class StudentCreateView(CreateView):
    model = Student
    form_class = StudentForm
    success_url = reverse_lazy('students:list')


class StudentUpdateView(UpdateView):
    model = Student
    form_class = StudentForm
    success_url = reverse_lazy('students:list')


class StudentDeleteView(DeleteView):
    model = Student
    success_url = reverse_lazy('students:list')


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer


class EnrollmentViewSet(viewsets.ModelViewSet):
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer


class EnrollmentCreateView(CreateView):
    model = Enrollment
    form_class = EnrollmentForm
    template_name = 'students/enrollment_form.html'
    success_url = reverse_lazy('students:list')

    def get_initial(self):
        initial = super().get_initial()
        student_id = self.request.GET.get('student_id')
        if student_id:
            initial['student'] = student_id
        return initial


class EnrollmentUpdateView(UpdateView):
    model = Enrollment
    form_class = EnrollmentForm
    template_name = 'students/enrollment_form.html'
    success_url = reverse_lazy('students:list')


class EnrollmentDeleteView(DeleteView):
    model = Enrollment
    template_name = 'students/enrollment_confirm_delete.html'
    success_url = reverse_lazy('students:list')
