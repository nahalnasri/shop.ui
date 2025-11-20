
# user/views.py
import email

from django.contrib.auth.models import User
from django.contrib.sites import requests

from rest_framework.permissions import AllowAny

from user.models import MyToken
from utils.constant import USER_REGISTER, USER_LOGIN, USER_EDIT_PROFILE

from django.shortcuts import render, redirect
from django.contrib import messages
from rest_framework.views import APIView
from user.forms import UserRegisterForm, UserRegisterVerifyForm, UserLoginForm, UserEditProfileForm
from utils.constant import USER_TOKEN, USER_REGISTER_VERIFY
import requests

from utils.utils import my_login

# از این کلاس برای پیش ثبت نام و اعتبارسنچی استفاده میشود
class UserRegister(APIView):
    permission_classes = [AllowAny]
    def get(self, request):
        # نمایش فرم ثبت نام اولیه
        return render(request, 'user/register.html', {'form': UserRegisterForm(),
                                                      'form_header':'ثبت نام',
                                                      'form_submit':'ارسال کد فعال سازی'})


    def post(self, request):
        form = UserRegisterForm(request.POST)

        if form.is_valid():
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password')
            password2 = form.cleaned_data.get('password2')

            if password != password2:
                messages.error(request, 'رمز عبور و تکرار آن مطابقت ندارند.')
                return render(request, 'user/register.html', {'form': form})

            # 1. ایمیل رو در session ذخیره می‌کنیم تا بعداً در صفحه تایید استفاده کنیم
            request.session['verification_email'] = email
            request.session['verification_password'] = password

            print("Session data saved:", request.session.items())  # این خط رو اضافه کن

            # --- شروع بخش دیباگ ---
            print("=" * 50)
            print(f"در حال ارسال درخواست به آدرس: {USER_REGISTER_VERIFY}")
            print(f"توکن استفاده شده: {USER_TOKEN}")
            print(f"ایمیل ارسالی: {email}")
            # --- پایان بخش دیباگ ---

            # 2. درخواست برای ارسال کد تایید به بک اند دوم رو می‌فرستیم
            try:
                response = requests.post(USER_REGISTER_VERIFY, json={'token': USER_TOKEN, 'email': email})

                # --- شروع بخش دیباگ ---
                print(f"وضعیت پاسخ سرور (Status Code): {response.status_code}")
                print(f"متن کامل پاسخ سرور (Response Text): {response.text}")
                print("=" * 50)
                # --- پایان بخش دیباگ ---

                # 3. بررسی می‌کنیم که آیا درخواست موفقیت‌آمیز بوده یا نه
                if response.status_code == 200:
                    messages.success(request, 'ایمیل فعالسازی برای شما ارسال شد.')
                    # اگر موفق بود، کاربر رو به صفحه وارد کردن کد تایید هدایت می‌کنیم
                    return redirect("user:register_verify")
                else:
                    # اگر بک اند دوم خطایی برگردوند (مثلاً توکن اشتباه بود)
                    messages.error(request, f'خطا در ارسال کد تایید. وضعیت: {response.status_code}')
                    return render(request, 'user/register.html', {'form': form})

            except requests.exceptions.RequestException as e:
                # اگر مشکل در اتصال به اینترنت یا بک اند دوم وجود داشت
                # --- شروع بخش دیباگ ---
                print(f"خطا در اتصال به سرور: {e}")
                print("=" * 50)
                # --- پایان بخش دیباگ ---
                messages.error(request, 'خطا در ارتباط با سرور ارسال کد تایید.')
                return render(request, 'user/register.html', {'form': form})

        # اگر فرم از اول معتبر نبود
        return render(request, 'user/register.html', {'form': form})


# ثبت نام کامل کاربر بعد از اعتبارسنجی ایمیل
class UserRegisterVerify(APIView):
    def get(self, request):
        form = UserRegisterVerifyForm()
        return render(request, 'user/register_verify.html', {'form': form})

    def post(self, request):
        form = UserRegisterVerifyForm(request.POST)

        email = request.session.get('verification_email')
        password = request.session.get('verification_password')

        if not email or not password:
            messages.error(request, 'جلسه شما منقضی شده است. لطفا دوباره ثبت‌نام کنید.')
            return redirect("user:register")

        if form.is_valid():
            code = form.cleaned_data.get('code')
            url = USER_REGISTER

            data = {
                'code': code,
                'token': USER_TOKEN,
                'email': email,
                'name': "nahal",
                'phone': "0912345678",
                'password': password,
                'user_name': email,
                'profile_image': ""
            }

            # --- شروع بخش دیباگ جدید ---
            print("=" * 50)
            print(f"در حال ارسال درخواست نهایی به آدرس: {url}")
            print(f"داده‌های ارسالی: {data}")
            # --- پایان بخش دیباگ جدید ---

            try:
                response = requests.post(url, json=data)

                # --- شروع بخش دیباگ جدید ---
                print(f"وضعیت پاسخ سرور نهایی (Status Code): {response.status_code}")
                print(f"متن کامل پاسخ سرور نهایی (Response Text): {response.text}")

                # سعی کن پاسخ را به صورت JSON نمایش بده، اگر ممکن بود
                try:
                    print(f"پاسخ JSON: {response.json()}")
                except ValueError:
                    print("پاسخ سرور JSON معتبر نبود.")
                print("=" * 50)
                # --- پایان بخش دیباگ جدید ---

                # 2. بررسی وضعیت پاسخ از بک اند
                if response.status_code == 201:
                    messages.success(request, 'ثبت نام شما با موفقیت انجام شد!')
                    user=User.objects.create_user(username=email, password=password)
                    request.session.flush()
                    token_login=response.json()['token_login']
                    request.session['token'] = response.json()['token']
                    MyToken.objects.create(user=user,token=token_login)
                    my_login(request, email, password, token_login)
                    return redirect("user:register")  # مطمئن شوید این نام در urls.py شما وجود دارد

                else:
                    # اگر بک اند خطا داد (مثلاً کد اشتباه بود)
                    # متن خطا رو از بک اند بگیر و به کاربر نشون بده
                    try:
                        error_data = response.json()
                        error_message = error_data.get('error', 'کد تایید اشتباه است.')
                    except ValueError:
                        error_message = f"خطایی از سمت سرور رخ داد. کد وضعیت: {response.status_code}"

                    messages.error(request, error_message)
                    return render(request, 'user/register_verify.html', {'form': form})

            except requests.exceptions.RequestException as e:
                # --- شروع بخش دیباگ جدید ---
                print(f"خطا در اتصال به سرور نهایی: {e}")
                print("=" * 50)
                # --- پایان بخش دیباگ جدید ---
                messages.error(request, 'خطا در ارتباط با سرور. لطفا دوباره تلاش کنید.')
                return render(request, 'user/register_verify.html', {'form': form})

        return render(request, 'user/register_verify.html', {'form': form})




# لاگین از طریق ایمیل
class UserLogin(APIView):
    def get(self, request):
        form = UserLoginForm()
        return render(request, 'user/login.html', {'form': form,
                                                   'form_header':'ورود به حساب کاربری',
                                                   'form_submit':'ورود'})
    def post(self, request):
        form = UserLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password')
            url= USER_LOGIN
            data={
                'email': email,
                'password': password,
                'token': USER_TOKEN,
            }
            response = requests.post(url, json=data)
            if response.status_code == 200:
                request.session['token']=response.json()['token']
                my_login(request, email, password, response.json()['token'])
                messages.success(request, response.json()['status'])
            else:
                messages.error(request,response.json()['error'])

        return redirect('user:register')



# ویرایش حساب کاربری
class UserEditProfile(APIView):
    def get(self, request):
        form = UserEditProfileForm()
        return render(request, 'user/edit_profile.html', {'form': form,
                                                          'form_header': 'ویرایش پروفایل',
                                                          'form_submit': 'انجام'})


    def post(self, request):
        form=UserEditProfileForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data.get('name')
            user_name = form.cleaned_data.get('user_name')
            profile_image = form.cleaned_data.get('profile_image')

            url=USER_EDIT_PROFILE
            token_login=request.session['token']
            data={
                'name': name,
                'user_name': user_name,
                'profile_image': profile_image,
                'token': USER_TOKEN,
                'token_login': token_login,
            }
            response = requests.post(url, json=data)
            if response.status_code == 200:
                messages.success(request,response.json()['status'])
                return redirect("user:register")
            else:
                messages.error(request,response.json()['error'])

        return render(request, 'user/edit_profile.html', {'form': form,
                                                          'form_header': 'ویرایش پروفایل',
                                                          'form_submit': 'انجام'})
