from django import forms
from .models import CustomUser, Login, PasswordReset


class RegistrationForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={"class": "form-control", "required": "required"}
        )
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={"class": "form-control", "required": "required"}
        )
    )

    class Meta:
        model = CustomUser
        fields = [
            "first_name",
            "last_name",
            "email",
            "phone_number",
        ]
        widgets = {
            "first_name": forms.TextInput(
                attrs={"class": "form-control", "required": "required"},
            ),
            "last_name": forms.TextInput(
                attrs={"class": "form-control", "required": "required"},
            ),
            "email": forms.EmailInput(
                attrs={
                    "class": "form-control",
                    "type": "email",
                    "required": "required",
                },
            ),
            "phone_number": forms.TextInput(
                attrs={"class": "form-control", "required": "required"},
            ),
        }

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password and confirm_password and password != confirm_password:
            self.add_error("confirm_password", "Passwords do not match.")

        return cleaned_data

class LoginForm(forms.ModelForm):
    class Meta:
        model = Login
        fields = ["email", "password"]
        widgets = {
            "email": forms.EmailInput(
                attrs={
                    "class": "form-control",
                    "type": "email",
                    "required": "required",
                },
            ),
            "password": forms.PasswordInput(
                attrs={"class": "form-control", "required": "required"}
            ),
        }


class PasswordResetForm(forms.ModelForm):
    class Meta:
        model = PasswordReset
        fields = ["email", ]
        widgets = {
            "email": forms.EmailInput(
                attrs={
                    "class": "form-control",
                    "type": "email",
                    "required": "required",
                },
            ),
        }
