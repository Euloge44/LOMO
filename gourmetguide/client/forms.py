from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import User


class SignUpForm(UserCreationForm):
    role = forms.ChoiceField(choices=User.Roles.choices, label="Rôle")
    email = forms.EmailField(required=True)
    phone_number = forms.CharField(required=False, label="Téléphone")
    address = forms.CharField(required=False, label="Adresse")
    avatar = forms.ImageField(required=False, label="Photo de profil")

    class Meta(UserCreationForm.Meta):
        model = User
        fields = (
            'username', 'email', 'password1', 'password2',
            'role', 'phone_number', 'address', 'avatar'
        )