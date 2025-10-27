from django import forms

class EmailMarketing(forms.Form):
    email = forms.EmailField(label='ایمیل خود را وارد کنید')