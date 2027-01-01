from django import forms

from .models import UserName


class UserNameForm(forms.ModelForm):
    name = forms.CharField(
        label="Имя",
        max_length=255,
        strip=True,
        error_messages={"required": "Пожалуйста, введите имя."},
    )

    class Meta:
        model = UserName
        fields = ["name"]
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "maxlength": "255",
                    "placeholder": "Например, Анна",
                    "autocomplete": "given-name",
                }
            )
        }
