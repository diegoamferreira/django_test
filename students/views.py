from django.urls import reverse_lazy
from django import forms
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Student, Course, Enrollment
from .forms import StudentForm, CourseForm, EnrollmentForm


class StudentListView(ListView):
    model = Student
    context_object_name = 'students'


class StudentDetailView(DetailView):
    model = Student
    context_object_name = 'student'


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


# Course Views
class CourseListView(ListView):
    model = Course
    context_object_name = 'courses'
    template_name = 'students/course_list.html'


class CourseCreateView(CreateView):
    model = Course
    form_class = CourseForm
    template_name = 'students/course_form.html'
    success_url = reverse_lazy('students:course_list')


class CourseDetailView(DetailView):
    model = Course
    context_object_name = 'course'
    template_name = 'students/course_detail.html'


class CourseUpdateView(UpdateView):
    model = Course
    form_class = CourseForm
    template_name = 'students/course_form.html'
    success_url = reverse_lazy('students:course_list')


class CourseDeleteView(DeleteView):
    model = Course
    template_name = 'students/course_confirm_delete.html'
    success_url = reverse_lazy('students:course_list')


# Enrollment Views
class EnrollmentListView(ListView):
    model = Enrollment
    context_object_name = 'enrollments'
    template_name = 'students/enrollment_list.html'


class EnrollmentCreateView(CreateView):
    model = Enrollment
    form_class = EnrollmentForm
    template_name = 'students/enrollment_form.html'
    success_url = reverse_lazy('students:enrollment_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Passa todos os alunos com seus nomes para o JavaScript
        students_data = {}
        for student in Student.objects.all():
            students_data[student.id] = {
                'first_name': student.first_name,
                'full_name': f"{student.first_name} {student.last_name}"
            }
        context['students_data'] = students_data
        return context


class EnrollmentDetailView(DetailView):
    model = Enrollment
    context_object_name = 'enrollment'
    template_name = 'students/enrollment_detail.html'


class EnrollmentDeleteView(DeleteView):
    model = Enrollment
    template_name = 'students/enrollment_confirm_delete.html'
    success_url = reverse_lazy('students:enrollment_list')
