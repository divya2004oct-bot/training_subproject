from django.urls import path
from . import views

urlpatterns = [
    path('', views.training_dashboard, name='training_dashboard'),
    path('modules/', views.training_modules, name='training_modules'),
    path('modules/create/', views.create_training_module, name='create_module'),
    path('modules/<int:module_id>/', views.training_detail, name='training_detail'),
    path('modules/<int:module_id>/delete/', views.delete_training_module, name='delete_module'),
    path('assign/', views.assign_training, name='assign_training'),
    path('progress/', views.training_progress, name='training_progress'),
    path('my-training/', views.my_training, name='my_training'),
    path('update-progress/<int:progress_id>/', views.update_progress, name='update_progress'),
]