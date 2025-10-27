# user/forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser
#
# class RegisterForm(UserCreationForm):
#     email = forms.EmailField(required=True)
#     phone = forms.CharField(max_length=15, required=False)
#
#     class Meta:
#         model = CustomUser
#         fields = ('username', 'email', 'phone', 'password1', 'password2')
#
#     def __init__(self, *args, **kwargs):
#         super().__init__(*args, **kwargs)
#         # اضافه کردن کلاس فرم به فیلدها
#         for field in self.fields:
#             self.fields[field].widget.attrs.update({'class': 'form-control'})


from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser


# فرم ثبت‌نام
class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'password1', 'password2']


# فرم ورود
class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)


class CommentForm:
    pass