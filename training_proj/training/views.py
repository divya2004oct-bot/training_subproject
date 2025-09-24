from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import JsonResponse
from .models import Employee, TrainingModule, EmployeeTrainingProgress
from .forms import TrainingModuleForm, AssignTrainingForm, UpdateProgressForm

def is_admin(user):
    try:
        return user.employee.role == 'admin'
    except:
        return False

def is_hr_or_admin(user):
    try:
        return user.employee.role in ['admin', 'hr']
    except:
        return False

@login_required
def training_dashboard(request):
    user_role = request.user.employee.role if hasattr(request.user, 'employee') else None
    context = {
        'role': user_role,
        'total_modules': TrainingModule.objects.count(),
        'total_progress': EmployeeTrainingProgress.objects.count(),
    }
    return render(request, 'training/training_dashboard.html', context)

@login_required
@user_passes_test(is_hr_or_admin)
def create_training_module(request):
    if request.method == 'POST':
        form = TrainingModuleForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Training module created successfully!')
            return redirect('training_modules')
    else:
        form = TrainingModuleForm()
    
    return render(request, 'training/create_module.html', {'form': form})

@login_required
@user_passes_test(is_hr_or_admin)
def training_modules(request):
    modules = TrainingModule.objects.all()
    return render(request, 'training/training_modules.html', {'modules': modules})

@login_required
@user_passes_test(is_hr_or_admin)
def assign_training(request):
    if request.method == 'POST':
        form = AssignTrainingForm(request.POST)
        if form.is_valid():
            training_assignment = form.save(commit=False)
            
            # Check if training already assigned
            existing = EmployeeTrainingProgress.objects.filter(
                employee=training_assignment.employee,
                module=training_assignment.module
            ).first()
            
            if existing:
                messages.warning(request, 'Training already assigned to this employee.')
            else:
                training_assignment.save()
                messages.success(request, 'Training assigned successfully!')
            
            return redirect('training_progress')
    else:
        form = AssignTrainingForm()
    
    employees = Employee.objects.all()
    modules = TrainingModule.objects.all()
    
    return render(request, 'training/assign_training.html', {
        'form': form,
        'employees': employees,
        'modules': modules
    })

@login_required
@user_passes_test(is_hr_or_admin)
def training_progress(request):
    progress_records = EmployeeTrainingProgress.objects.select_related('employee', 'module').all()
    
    # Filter options
    status_filter = request.GET.get('status', '')
    if status_filter:
        progress_records = progress_records.filter(status=status_filter)
    
    return render(request, 'training/training_progress.html', {
        'progress_records': progress_records,
        'status_filter': status_filter
    })

@login_required
def my_training(request):
    employee = request.user.employee
    progress_records = EmployeeTrainingProgress.objects.filter(
        employee=employee
    ).select_related('module')
    
    return render(request, 'training/my_training.html', {
        'progress_records': progress_records
    })

@login_required
def update_progress(request, progress_id):
    progress = get_object_or_404(EmployeeTrainingProgress, id=progress_id)
    
    # Check if user owns this training or is admin/hr
    if not (request.user.employee.role in ['admin', 'hr'] or request.user.employee == progress.employee):
        messages.error(request, 'You do not have permission to update this training.')
        return redirect('my_training')
    
    if request.method == 'POST':
        form = UpdateProgressForm(request.POST, instance=progress)
        if form.is_valid():
            form.save()
            messages.success(request, 'Progress updated successfully!')
            return redirect('my_training')
    else:
        form = UpdateProgressForm(instance=progress)
    
    return render(request, 'training/update_progress.html', {
        'form': form,
        'progress': progress
    })

@login_required
@user_passes_test(is_hr_or_admin)
def training_detail(request, module_id):
    module = get_object_or_404(TrainingModule, id=module_id)
    progress_records = EmployeeTrainingProgress.objects.filter(module=module)
    
    # Calculate statistics
    total_assignments = progress_records.count()
    completed = progress_records.filter(status='completed').count()
    in_progress = progress_records.filter(status='in_progress').count()
    not_started = progress_records.filter(status='not_started').count()
    
    context = {
        'module': module,
        'progress_records': progress_records,
        'total_assignments': total_assignments,
        'completed': completed,
        'in_progress': in_progress,
        'not_started': not_started,
        'completion_rate': (completed / total_assignments * 100) if total_assignments > 0 else 0,
    }
    
    return render(request, 'training/training_detail.html', context)

@login_required
@user_passes_test(is_hr_or_admin)
def delete_training_module(request, module_id):
    module = get_object_or_404(TrainingModule, id=module_id)
    
    if request.method == 'POST':
        module.delete()
        messages.success(request, 'Training module deleted successfully!')
        return redirect('training_modules')
    
    return render(request, 'training/delete_module.html', {'module': module})