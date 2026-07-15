from django.shortcuts import render
from django.shortcuts import render, redirect, get_object_or_404

from .models import Employee, Student
from .form import EmployeeForm, StudentForm


def home(request):
    return render(request, 'home.html')


# Employee

def employee_list(request):

    employees = Employee.objects.all()

    return render(request, 'employee_list.html',
                  {'employees': employees})


def employee_add(request):

    if request.method == 'POST':
        form = EmployeeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('employee_list')

    else:
        form = EmployeeForm()

    return render(request,
                  'employee_form.html',
                  {'form': form})


def employee_edit(request, id):

    employee = get_object_or_404(Employee, id=id)

    if request.method == 'POST':

        form = EmployeeForm(request.POST,
                            instance=employee)

        if form.is_valid():
            form.save()
            return redirect('employee_list')

    else:
        form = EmployeeForm(instance=employee)

    return render(request,
                  'employee_form.html',
                  {'form': form})


def employee_delete(request, id):

    employee = get_object_or_404(Employee, id=id)

    employee.delete()

    return redirect('employee_list')


# Student

def student_list(request):

    students = Student.objects.all()

    return render(request,
                  'student_list.html',
                  {'students': students})


def student_add(request):

    if request.method == 'POST':

        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('student_list')

    else:
        form = StudentForm()

    return render(request,
                  'student_form.html',
                  {'form': form})


def student_edit(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':

        form = StudentForm(request.POST,
                           instance=student)

        if form.is_valid():
            form.save()
            return redirect('student_list')

    else:
        form = StudentForm(instance=student)

    return render(request,
                  'student_form.html',
                  {'form': form})


def student_delete(request, id):

    student = get_object_or_404(Student, id=id)

    student.delete()

    return redirect('student_list')

# Create your views here.
