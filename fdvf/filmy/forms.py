from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Uzivatel, Hodnoceni

class RegistraceForm(UserCreationForm):
    class Meta:
        model = Uzivatel
        fields = ['username', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.help_text = None

class HodnoceniForm(forms.ModelForm):
    class Meta:
        model = Hodnoceni
        fields = ['hodnota']