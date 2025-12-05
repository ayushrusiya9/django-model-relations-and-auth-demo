from django.db import models

# One-to-Many: One Department has many Employees
class Department(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=120, blank=True)

    def __str__(self):
        return self.name

# Employee used in multiple relationships
class Employee(models.Model):
    full_name = models.CharField(max_length=120)
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name='employees'
    )

    def __str__(self):
        return self.full_name

# One-to-One: One Employee has exactly one ID Card
class EmployeeIDCard(models.Model):
    employee = models.OneToOneField(
        Employee,
        on_delete=models.CASCADE,
        related_name='id_card'
    )
    card_number = models.CharField(max_length=20, unique=True)
    issue_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.employee.full_name} - {self.card_number}"

# Many-to-Many: Many Employees work on many Projects
class Project(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    employees = models.ManyToManyField(
        Employee,
        related_name='projects',
        blank=True
    )

    def __str__(self):
        return self.title
