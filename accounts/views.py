from django.shortcuts import render, redirect
from .models import CustomUser, Login
from .forms import RegistrationForm, LoginForm
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout

# For Account Email Verification
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.core.mail import send_mail
from django.urls import reverse

User = CustomUser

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
            user = CustomUser.objects.create_user(
                email=email,
                username=username,
                password=form.cleaned_data["password"],
                first_name=form.cleaned_data["first_name"],
                last_name=form.cleaned_data["last_name"],
                phone_number=form.cleaned_data["phone_number"],
            )

            
            # Generate unique token and encoded user ID
            uid = urlsafe_base64_encode(force_bytes(user.pk))
            token = default_token_generator.make_token(user)

            # Build the full activation URL
            activation_link = request.build_absolute_uri(
                reverse("activate", kwargs={"uidb64": uid, "token": token})
            )

            # Send the verification email
            send_mail(
                subject="Activate your account",
                message=f"Hi {user.username},\n\nClick the link below to verify your email:\n{activation_link}",
                from_email="logiclanesolutions@gmail.com",
                recipient_list=[user.email],
                fail_silently=False,
            )

            messages.success(
                request, "Registration was successful, Account needs to be activated"
            )
            return redirect("/accounts/login/?next=login&email=" +email)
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
            print(email, password)
            user = authenticate(request, email=email, password=password)
            if user:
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



def activate(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    # Check if the user exists and the token is valid
    if user is not None and default_token_generator.check_token(user, token):
        user.is_active = True
        user.save()
        return redirect("login")
    else:
        return redirect("register")