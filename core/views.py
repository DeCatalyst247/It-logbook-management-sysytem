from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
# Create your views here.


from django.shortcuts import render
from accounts.decorators import (
    student_required,
    supervisor_required,
    admin_required
)

def home(request):
    return render(request,"core/home.html")

#    return render(request,'core/hoo.html')

#def about(request):
 #   return render(request,'core/hoo.html')

@student_required
def student_dashboard(request):
    return render(request, "core/student_dashboard.html")


@supervisor_required
def supervisor_dashboard(request):
    return render(request, "core/supervisor_dashboard.html")


@admin_required
def admin_dashboard(request):
    return render(request, "core/admin_dashboard.html")