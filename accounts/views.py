from django.shortcuts import render, redirect
from .models import CustomUser, Login
from .forms import RegistrationForm, LoginForm
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout


def register(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]
            confirm_password = form.cleaned_data["confirm_password"]
            if password != confirm_password:
                form.add_error("confirm_password", "Passwords do not match.")
                return render(request, "accounts/register.html", {"form": form})
            username = email.split("@")[0]
            CustomUser.objects.create_user(
                email=email,
                username=username,
                password=form.cleaned_data["password"],
                first_name=form.cleaned_data["first_name"],
                last_name=form.cleaned_data["last_name"],
                phone_number=form.cleaned_data["phone_number"],
            )
            messages.success(request, "Registration was successful")
            return redirect("/")
        else:
            messages.error(request, "Registration not completed")
    else:
        form = RegistrationForm()

    return render(request, "accounts/register.html", {"form": form})


def login_user(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]
          
            user = authenticate(request, email=email, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, "Login successfully")
                return redirect("/")
            else:
                messages.error(request, "Check your credentials")
    else:
        form = LoginForm()

    return render(request, "accounts/login.html", {"form": form})


def logout(request):
    # logout()
    return render(request, "accounts/logout.html")
