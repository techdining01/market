# from django.db import models
# from django.contrib.auth.models import (
#     BaseUserManager,
#     AbstractUser,
# )


# class UserManager(BaseUserManager):
#     def create_user(self, email, username, password=None, **extra_fields):
#         if not email:
#             raise ValueError("Email is required")
#         if not username:
#             raise ValueError("Username is required")

#         email = self.normalize_email(email)

#         user = self.model(
#             email=email,
#             username=username,
#             **extra_fields,
#         )

#         user.set_password(password)
#         user.save(using=self._db)
#         return user

#     def create_superuser(self, email, username, password=None, **extra_fields):
#         extra_fields.setdefault("is_active", True)
#         extra_fields.setdefault("is_staff", True)
#         extra_fields.setdefault("is_superuser", True)

#         return self.create_user(email, username, password, **extra_fields)


# class CustomUser(AbstractUser):
#     username = models.CharField(max_length=50, unique=True)
#     email = models.EmailField(max_length=70, unique=True)
#     first_name = models.CharField(max_length=50)
#     last_name = models.CharField(max_length=60)
#     phone_number = models.CharField(max_length=15, unique=True, blank=True, null=True)


#     objects = UserManager()

#     USERNAME_FIELD = "email"
#     REQUIRED_FIELDS = ["username", "first_name", "last_name"]

#     def __str__(self):
#         return self.email


from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager


class CustomUserManager(BaseUserManager):
    def create_user(self, email, username, password=None, **extra_fields):
        if not email:
            raise ValueError("Email must be provided")
        if not username:
            raise ValueError("Username is needed")

        email = self.normalize_email(email)

        user = self.model(
            email=email,
            username=username,
            **extra_fields,
        )

        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, username, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)

        return self.create_user(email, username, password, **extra_fields)


class CustomUser(AbstractUser):
    username = models.CharField(max_length=50, unique=True)
    email = models.EmailField(max_length=100, unique=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    phone_number = models.CharField(max_length=15, unique=True, blank=True, null=True)
    last_login = models.DateTimeField(auto_now=True, null=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    is_active = models.BooleanField(default=False)
    objects = CustomUserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = [
        "username",
        "first_name",
        "last_name",
        "phone_number",
    ]

    class Meta:
        ordering = ["email", "-last_login"]

    def get_ip_address(self, request):
        x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
        if x_forwarded_for:
            ip = x_forwarded_for.split(",")[0].strip()
        else:
            ip = request.META.get("REMOTE_ADDR")
        self.ip_address = ip
        self.save()
        return self.ip_address

    def __str__(self):
        return self.email


class Login(models.Model):
    email = models.EmailField(max_length=100)
    password = models.CharField(max_length=100)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def get_ip_address(self, request):
        x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
        if x_forwarded_for:
            ip = x_forwarded_for.split(",")[0].strip()
        else:
            ip = request.META.get("REMOTE_ADDR")
        self.ip_address = ip
        self.save()
        return self.ip_address

    def __str__(self):
        return f"Login by {self.email} from {self.ip_address} at {self.timestamp}"


class PasswordReset(models.Model):
    email = models.EmailField(max_length=50)

    def __str__(self):
        return self.email