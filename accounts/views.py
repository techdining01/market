from django.shortcuts import render, redirect
from .models import CustomUser
from .forms import RegistrationForm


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
            return redirect("/")
    else:
        form = RegistrationForm()

    return render(request, "accounts/register.html", {"form": form})


def login(request):
    return render(request, "accounts/login.html")


def logout(request):
    return render(request, "accounts/logout.html")
