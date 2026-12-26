from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Profile


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    role = forms.ChoiceField(
        choices=Profile.ROLE_CHOICES, widget=forms.RadioSelect, initial="volunteer"
    )
    phone = forms.CharField(max_length=20, required=False)
    location = forms.CharField(max_length=100, required=False)

    field_order = ["username", "email", "role", "phone", "location", "password1", "password2"]

    class Meta(UserCreationForm.Meta):
        fields = ("username", "email")

    def save(self, commit=True):
        user = super().save(commit=commit)
        if commit:
            Profile.objects.create(
                user=user,
                role=self.cleaned_data["role"],
                phone=self.cleaned_data["phone"],
                location=self.cleaned_data["location"],
            )
        return user