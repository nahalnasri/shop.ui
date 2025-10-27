# forms.py

from django import forms
from django.forms import Form


class UserRegisterForm(Form):
    email = forms.EmailField()