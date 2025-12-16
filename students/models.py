from django.db import models


class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    enrollment_date = models.DateField()
    active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Course(models.Model):
    name = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    enrolled_on = models.DateField(auto_now_add=True)
    is_free = models.BooleanField(default=False)

    class Meta:
        unique_together = ['student', 'course']  # Não permite inscrição duplicada no mesmo curso

    def __str__(self):
        return f"{self.student} enrolled in {self.course}"
    
    def save(self, *args, **kwargs):        
        if self.student.first_name.upper().startswith('A'):
            self.is_free = True
        super().save(*args, **kwargs)