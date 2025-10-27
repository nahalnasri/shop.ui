from django import forms

class UserRegisterForm(forms.Form):
    email = forms.EmailField()
    phone=forms.CharField(max_length=15)
    widget=forms.TextInput(attrs={'class':'form-control'})