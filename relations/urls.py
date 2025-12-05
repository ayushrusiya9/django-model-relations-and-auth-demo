from django.urls import path
from .views import (
    signup_view,
    CustomLoginView,
    department_list,
    employee_list,
    idcard_list,
    project_list,
    landing_page
)

urlpatterns = [
    path('signup/', signup_view, name='signup'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', landing_page, name='landing_page',),

    path('departments/', department_list, name='department_list'),
    path('employees/', employee_list, name='employee_list'),
    path('idcards/', idcard_list, name='idcard_list'),
    path('projects/', project_list, name='project_list'),
]
