from django import forms
from .models import TrainingModule, EmployeeTrainingProgress

class TrainingModuleForm(forms.ModelForm):
    class Meta:
        model = TrainingModule
        fields = ['title', 'description', 'duration_hours', 'difficulty', 'required_for_all']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

class AssignTrainingForm(forms.ModelForm):
    class Meta:
        model = EmployeeTrainingProgress
        fields = ['employee', 'module', 'due_date']
        widgets = {
            'due_date': forms.DateInput(attrs={'type': 'date'}),
        }

class UpdateProgressForm(forms.ModelForm):
    class Meta:
        model = EmployeeTrainingProgress
        fields = ['progress_percent', 'score', 'notes']
        widgets = {
            'progress_percent': forms.NumberInput(attrs={'min': 0, 'max': 100}),
            'score': forms.NumberInput(attrs={'min': 0, 'max': 100}),
            'notes': forms.Textarea(attrs={'rows': 3}),
        }