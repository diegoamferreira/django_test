from django.urls import reverse_lazy
from django import forms
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Student
from .forms import StudentForm

class StudentListView(ListView):
    model = Student
    context_object_name = 'students'
    
    def get_queryset(self):
        queryset = super().get_queryset()
        active_params = self.request.GET.get('active')
        if active_params is not None:
            active_params = active_params.lower().strip()
            if active_params in ['true', 'ativo']:
                queryset = queryset.filter(active=True)
            elif active_params in ['false', 'inativo']:
                queryset = queryset.filter(active=False)
        return queryset


class StudentDetailView(DetailView):
    model = Student
    context_object_name = 'student'


class StudentCreateView(CreateView):
    model = Student
    form_class = StudentForm
    success_url = reverse_lazy('students:list')
    
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['enrollment_date'].widget = forms.DateInput(attrs={'type': 'date'})
        return form


class StudentUpdateView(UpdateView):
    model = Student
    form_class = StudentForm
    success_url = reverse_lazy('students:list')


class StudentDeleteView(DeleteView):
    model = Student
    success_url = reverse_lazy('students:list')
