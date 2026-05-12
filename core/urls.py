from django.urls import path
from . import views
from .views import (
    student_dashboard,home,
    supervisor_dashboard,
    admin_dashboard,
)


urlpatterns = [
    path('', home, name="home"),
   # path("hoo/",hoo, name="hoo"),
    path("student/", student_dashboard, name="student_dashboard"),
    path("supervisor/", supervisor_dashboard, name="supervisor_dashboard"),
    path("admin-dashboard/", admin_dashboard, name="admin_dashboard"),
]