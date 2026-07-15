from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('employees/', views.employee_list, name='employee_list'),

    path('employees/add/', views.employee_add, name='employee_add'),

    path('employees/edit/<int:id>/', views.employee_edit, name='employee_edit'),

    path('employees/delete/<int:id>/', views.employee_delete, name='employee_delete'),

    path('students/', views.student_list, name='student_list'),

    path('students/add/', views.student_add, name='student_add'),

    path('students/edit/<int:id>/', views.student_edit, name='student_edit'),

    path('students/delete/<int:id>/', views.student_delete, name='student_delete'),

]