# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .forms import RegisterForm


def register_view(request):
    form = RegisterForm(request.POST or None)

    if form.is_valid():
        user = form.save(commit=False)
        user.set_password(form.cleaned_data["password"])
        user.save()

        login(request, user)

        if user.is_student:
            return redirect("student_dashboard")
        elif user.is_supervisor:
            return redirect("supervisor_dashboard")
        else:
            return redirect("admin_dashboard")

    return render(request, "accounts/register.html", {"form": form})


def login_view(request):

    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        user = authenticate(request, email=email, password=password)

        if user:
            login(request, user)

            if user.is_student:
                return redirect("student_dashboard")
            elif user.is_supervisor:
                return redirect("supervisor_dashboard")
            else:
                return redirect("admin_dashboard")

    return render(request, "accounts/login.html")


def logout_view(request):
    logout(request)
    return redirect("login")