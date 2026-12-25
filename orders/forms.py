from django import forms
from .models import Order


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = [
            "first_name",
            "last_name",
            "phone",
            "email",
            "address_line_1",
            "address_line_2",
            "country",
            "state",
            "city",
            "order_note",
        ]

        widgets = {
            "first_name": forms.TextInput(
                attrs={"class": "form-control", "required": "required"},
            ),
            "last_name": forms.TextInput(
                attrs={"class": "form-control", "required": "required"}
            ),
            "phone": forms.TextInput(
                attrs={"class": "form-control", "required": "required"}
            ),
            "email": forms.TextInput(
                attrs={"class": "form-control", "required": "required"}
            ),
            "address_line_1": forms.TextInput(
                attrs={"class": "form-control", "required": "required"}
            ),
            "address_line_2": forms.TextInput(
                attrs={"class": "form-control", "required": "required"}
            ),
            "country": forms.TextInput(
                attrs={"class": "form-control", "required": "required"}
            ),
            "state": forms.TextInput(
                attrs={"class": "form-control", "required": "required"}
            ),
            "city": forms.TextInput(
                attrs={"class": "form-control", "required": "required"}
            ),
            "order_note": forms.Textarea(
                attrs={"class": "form-control", "rows": 4},
            ),
        }
