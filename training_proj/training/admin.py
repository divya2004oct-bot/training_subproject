from django.contrib import admin
from .models import Employee, TrainingModule, EmployeeTrainingProgress

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['user', 'employee_id', 'position', 'department', 'role']
    list_filter = ['department', 'role']
    search_fields = ['user__username', 'user__first_name', 'user__last_name', 'employee_id']

@admin.register(TrainingModule)
class TrainingModuleAdmin(admin.ModelAdmin):
    list_display = ['title', 'duration_hours', 'difficulty', 'required_for_all', 'created_at']
    list_filter = ['difficulty', 'required_for_all']
    search_fields = ['title', 'description']

@admin.register(EmployeeTrainingProgress)
class EmployeeTrainingProgressAdmin(admin.ModelAdmin):
    list_display = ['employee', 'module', 'status', 'progress_percent', 'due_date']
    list_filter = ['status', 'module', 'employee__department']
    search_fields = ['employee__user__username', 'module__title']