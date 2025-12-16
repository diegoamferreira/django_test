from django.contrib import admin
from .models import Student, Course, Enrollment


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'last_name', 'email', 'enrollment_date', 'active')
    search_fields = ('first_name', 'last_name', 'email')
    list_filter = ('active', 'enrollment_date')


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'created_at')
    search_fields = ('name',)
    list_filter = ('created_at',)


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'student', 'course', 'enrolled_on', 'is_free')
    search_fields = ('student__first_name', 'student__last_name', 'course__name')
    list_filter = ('is_free', 'enrolled_on')
    readonly_fields = ('is_free',)  # Apenas leitura pois é calculado automaticamente
