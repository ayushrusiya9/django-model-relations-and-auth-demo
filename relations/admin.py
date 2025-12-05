from django.contrib import admin
from .models import Department, Employee, EmployeeIDCard, Project

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'location')

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'department')

@admin.register(EmployeeIDCard)
class EmployeeIDCardAdmin(admin.ModelAdmin):
    list_display = ('employee', 'card_number', 'issue_date')

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title',)
    filter_horizontal = ('employees',)
