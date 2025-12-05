from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.contrib import messages

from .forms import (
    SignupForm,
    DepartmentForm,
    EmployeeForm,
    EmployeeIDCardForm,
    ProjectForm,
)
from .models import Department, Employee, EmployeeIDCard, Project

def landing_view(request):
    context = {}
    if request.user.is_authenticated:
        context.update({
            'departments_count': Department.objects.count(),
            'employees_count': Employee.objects.count(),
            'id_cards_count': EmployeeIDCard.objects.count(),
            'projects_count': Project.objects.count(),
        })
    return render(request, 'relations/landing.html', context)

def signup_view(request):
    if request.user.is_authenticated:
        return redirect('landing')

    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created and logged in.')
            return redirect('landing')
    else:
        form = SignupForm()
    return render(request, 'relations/signup.html', {'form': form})

class CustomLoginView(LoginView):
    template_name = 'relations/login.html'

def landing_page(request):
    return redirect('landing')

@login_required
def department_list(request):
    if request.method == 'POST':
        form = DepartmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Department added.')
            return redirect('department_list')
    else:
        form = DepartmentForm()
    departments = Department.objects.all()
    return render(request, 'relations/department_list.html', {
        'form': form,
        'departments': departments,
    })

@login_required
def employee_list(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Employee added.')
            return redirect('employee_list')
    else:
        form = EmployeeForm()
    employees = Employee.objects.select_related('department')
    return render(request, 'relations/employee_list.html', {
        'form': form,
        'employees': employees,
    })

@login_required
def idcard_list(request):
    if request.method == 'POST':
        form = EmployeeIDCardForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'ID Card created.')
            return redirect('idcard_list')
    else:
        form = EmployeeIDCardForm()
    idcards = EmployeeIDCard.objects.select_related('employee', 'employee__department')
    return render(request, 'relations/idcard_list.html', {
        'form': form,
        'idcards': idcards,
    })

@login_required
def project_list(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Project saved.')
            return redirect('project_list')
    else:
        form = ProjectForm()
    projects = Project.objects.prefetch_related('employees')
    return render(request, 'relations/project_list.html', {
        'form': form,
        'projects': projects,
    })
