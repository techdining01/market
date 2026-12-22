
from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.utils import timezone
from datetime import timedelta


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
    failed_attempts = models.PositiveIntegerField(default=0)
    locked_up_time = models.DateTimeField(null=True, blank=True)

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

    def is_locked_up(self):
        return (
            self.locked_up_time is not None
            and self.locked_up_time > timezone.now()
        )

    def locked_up(self):
        self.failed_attempts = 3
        self.locked_up_time = timezone.now() + timedelta(minutes=2)
        self.save(update_fields=["failed_attempts", "locked_up_time"])

    def unlock(self):
        self.failed_attempts = 0
        self.locked_up_time = None
        self.save(update_fields=["failed_attempts", "locked_up_time"])

    def __str__(self):
        return self.email


class Login(models.Model):
    email = models.EmailField(max_length=100)
    password = models.CharField(max_length=50)

    def __str__(self):
        return self.email


class LoginLog(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    email = models.EmailField(max_length=100)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    success = models.BooleanField(default=True)

    
    def __str__(self):
        return f"Login by {self.email} from {self.ip_address} at {self.timestamp}"


class PasswordReset(models.Model):
    email = models.EmailField(max_length=50)

    def __str__(self):
        return self.email