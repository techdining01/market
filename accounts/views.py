from django.shortcuts import render, redirect
from .models import CustomUser
from .forms import RegistrationForm, LoginForm, PasswordResetForm
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

# For Account Email Verification
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.conf import settings
from django.urls import reverse

# New imports for HTML templates
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.core.mail import EmailMultiAlternatives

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

            # 1. Render HTML content from your template
            html_content = render_to_string(
                "accounts/account_activation.html",
                {
                    "user": user,
                    "activation_link": activation_link,
                },
            )

            # 2. Create a plain-text fallback by stripping HTML tags
            text_content = strip_tags(html_content)

            # 3. Build and Send the verification email
            email = EmailMultiAlternatives(
                subject="Activate your account",
                body=text_content,  # Plain text version
                from_email="settings.DEFAULT_FROM_EMAIL",
                to=[user.email],
            )
            email.attach_alternative(html_content, "text/html")  # Attach HTML version
            email.send(fail_silently=False)
            messages.success(
                request, "Registration was successful, Account needs to be activated"
            )
            return redirect("/accounts/login/?keyword=verify&email=" + user.email)
        else:
            messages.error(request, "Registration not completed")
    else:
        form = RegistrationForm()

    return render(request, "accounts/register.html", {"form": form})


def activate(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64).decode())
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


def login_user(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]
            user = authenticate(request, email=email, password=password)
            if user:
                login(request, user)
                messages.success(request, "Login successfully")
                return redirect("dashboard")
            else:
                messages.error(request, "Check your credentials")
    else:
        form = LoginForm()

    return render(request, "accounts/login.html", {"form": form})


@login_required(login_url="login")
def logout_user(request):
    logout(request)
    return redirect("login")


@login_required(login_url="login")
def dashboard(request):
    print(request.user)
    return render(request, "accounts/dashboard.html")


def forget_password_form(request):
    if request.method == "POST":
        email = request.POST["email"]
        user_email = User.objects.filter(email=email).exists()
        if user_email:
            user = User.objects.get(email=email)
            uid = urlsafe_base64_encode(force_bytes(user.pk))
            token = default_token_generator.make_token(user)

            reset_link = request.build_absolute_uri(
                reverse("password_reset_validation", kwargs={"uidb64": uid, "token": token})
            )

            html_content = render_to_string(
                "accounts/password_reset_email.html",
                {
                    "user": user,
                    "reset_link": reset_link,
                },
            )

            text_content = strip_tags("html_content")

            email = EmailMultiAlternatives(
                subject="Reset your password",
                body=text_content,
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[user.email],
            )

            email.attach_alternative(html_content, "text/html")
            email.send(fail_silently=False)

            messages.success(request, "Almost done, check your mail")
            return redirect('login')
        else:
            messages.danger(
                request,
                "Something went wrong, can not process mail this time, please try again later ",
            )
            return redirect("forget_password_form")
    else:
        form = PasswordResetForm()
    return render(
        request,
        "accounts/forget_password_form.html",
        {"form": form},
    )


def password_reset_done(request):   
    return render(request, 'accounts/password_reset_done.html')


def change_password_form(request):
    if request.method == 'POST':
        new_password = request.POST['new_password']
        confirm_password = request.POST['confirm_password']

        if new_password == confirm_password:
            uid = request.session['uid']   
            user = User.objects.get(pk=uid)
            user.set_password(new_password)
            user.save()
            messages.success(request, "Your password has been reset")
            return redirect('login')
        else:
            messages.info(request, "Your password didn't match")
            return redirect('login')

    return render(request, "accounts/change_password_form.html")



def password_reset_validation(request, uidb64, token):

    try:
        uid = urlsafe_base64_decode(uidb64).decode()
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DOESNOTEXISTS):
        user = None

    # Check if the user exists and the token is valid
    if user is not None and default_token_generator.check_token(user, token):
        request.session['uid'] = uid
        messages.info(request, "Please reset your password")
        return redirect("change_password_form")
    else:
        messages.danger(request, "The link has expired")
        return redirect("forget_password_form")



