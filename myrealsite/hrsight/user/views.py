# # user/views.py
# from django.shortcuts import render, redirect
# from django.contrib.auth import login, logout
# from django.contrib.auth.views import LoginView
# from django.urls import reverse_lazy
# from .forms import RegisterForm
#
#
# class CustomLoginView(LoginView):
#     template_name = 'user/login.html'
#     redirect_authenticated_user = True
#     success_url = reverse_lazy('home')
#
#
# def register_view(request):
#     if request.user.is_authenticated:
#         return redirect('home')
#
#     if request.method == 'POST':
#         form = RegisterForm(request.POST)
#         if form.is_valid():
#             user = form.save()
#             login(request, user)
#             return redirect('home')
#     else:
#         form = RegisterForm()
#
#     return render(request, 'user/register.html', {'form': form})
#
#
# def logout_view(request):
#     logout(request)
#     return redirect('home')


from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .forms import RegisterForm, LoginForm
from .models import CustomUser
import uuid  # برای ساخت توکن تایید ایمیل

from django.shortcuts import render
from django.contrib.auth.decorators import login_required

# صفحه ثبت‌نام
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()

            # ساخت توکن تایید ایمیل
            user.verification_token = str(uuid.uuid4())
            user.save()

            # ارسال ایمیل تایید
            send_mail(
                'تایید ایمیل',
                f'برای تایید ایمیل روی لینک کلیک کنید: https://hrsight.com/verify/{user.verification_token}',
                settings.EMAIL_HOST_USER,
                [user.email],
                fail_silently=False,
            )

            messages.success(request, 'ثبت‌نام موفقیت‌آمیز بود. لطفا ایمیل خود را تایید کنید.')
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})


# صفحه ورود
def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)

            if user is not None:
                if user.is_verified:
                    login(request, user)
                    return redirect('home')  # به صفحه اصلی هدایت شود
                else:
                    messages.error(request, 'لطفا ابتدا ایمیل خود را تایید کنید.')
            else:
                messages.error(request, 'نام کاربری یا رمز عبور اشتباه است.')
    else:
        form = LoginForm()
    return render(request, 'accounts/login.html', {'form': form})


# صفحه خروج
def logout_view(request):
    logout(request)
    return redirect('home')


# تایید ایمیل
def verify_email(request, token):
    try:
        user = CustomUser.objects.get(verification_token=token)
        user.is_verified = True
        user.verification_token = None  # توکن را پاک می‌کنیم
        user.save()
        messages.success(request, 'ایمیل شما با موفقیت تایید شد. حالا می‌توانید وارد شوید.')
        return redirect('login')
    except CustomUser.DoesNotExist:
        messages.error(request, 'لینک تایید معتبر نیست.')
        return redirect('home')



@login_required
def profile_view(request):
    return render(request, 'user/profile.html')