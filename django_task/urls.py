from django.contrib import admin
from django.urls import path, include
from relations.views import landing_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', landing_view, name='landing'),
    path('relations/', include('relations.urls')),
]
