from django.contrib.auth.models import User
from training.models import Employee, TrainingModule, EmployeeTrainingProgress
from django.utils import timezone
from datetime import timedelta

# Create test users
admin_user = User.objects.create_user('admin', 'admin@company.com', 'admin123')
admin_user.first_name = 'Admin'
admin_user.last_name = 'User'
admin_user.save()

hr_user = User.objects.create_user('hr', 'hr@company.com', 'hr123')
hr_user.first_name = 'HR'
hr_user.last_name = 'Manager'
hr_user.save()

employee_user = User.objects.create_user('employee1', 'emp1@company.com', 'emp123')
employee_user.first_name = 'John'
employee_user.last_name = 'Doe'
employee_user.save()

# Create employees
admin_emp = Employee.objects.create(
    user=admin_user,
    employee_id='ADM001',
    position='System Administrator',
    department='IT',
    role='admin'
)

hr_emp = Employee.objects.create(
    user=hr_user,
    employee_id='HR001',
    position='HR Manager',
    department='HR',
    role='hr'
)

emp1 = Employee.objects.create(
    user=employee_user,
    employee_id='EMP001',
    position='Software Developer',
    department='Engineering',
    role='employee'
)

# Create training modules
module1 = TrainingModule.objects.create(
    title='Company Orientation',
    description='Introduction to company policies, culture, and values',
    duration_hours=4,
    difficulty='beginner',
    required_for_all=True
)

module2 = TrainingModule.objects.create(
    title='Technical Skills Training',
    description='Advanced technical training for engineering team',
    duration_hours=16,
    difficulty='advanced',
    required_for_all=False
)

module3 = TrainingModule.objects.create(
    title='Safety Procedures',
    description='Workplace safety and emergency procedures',
    duration_hours=2,
    difficulty='beginner',
    required_for_all=True
)

# Assign training
due_date = timezone.now().date() + timedelta(days=30)

EmployeeTrainingProgress.objects.create(
    employee=emp1,
    module=module1,
    due_date=due_date,
    progress_percent=100,
    status='completed'
)

EmployeeTrainingProgress.objects.create(
    employee=emp1,
    module=module2,
    due_date=due_date,
    progress_percent=50,
    status='in_progress'
)

EmployeeTrainingProgress.objects.create(
    employee=emp1,
    module=module3,
    due_date=due_date,
    progress_percent=0,
    status='not_started'
)