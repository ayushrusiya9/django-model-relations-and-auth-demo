from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Department, Employee, EmployeeIDCard, Project

class BaseStyledForm(forms.ModelForm):
    """Inject Bootstrap classes into all widgets."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.CheckboxSelectMultiple):
                
                field.widget.attrs.update({
                    "class": "form-check-input"
                })
            else:
                field.widget.attrs.update({
                    "class": "form-control"
                })


class SignupForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # apply bootstrap to all default fields
        for field in self.fields.values():
            field.widget.attrs.update({"class": "form-control"})


class DepartmentForm(BaseStyledForm):
    class Meta:
        model = Department
        fields = ['name', 'location']


class EmployeeForm(BaseStyledForm):
    class Meta:
        model = Employee
        fields = ['full_name', 'department']


class EmployeeIDCardForm(BaseStyledForm):
    class Meta:
        model = EmployeeIDCard
        fields = ['employee', 'card_number']


class ProjectForm(BaseStyledForm):
    class Meta:
        model = Project
        fields = ['title', 'description', 'employees']
        widgets = {
            'employees': forms.CheckboxSelectMultiple(attrs={"class": "form-check-input"})
        }
