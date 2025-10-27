import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from logging import exception

from django.shortcuts import render
from .forms import EmailMarketing
# Create your views here.
smtp_server = 'smtp.gmail.com'
smtp_port = 587
username='nahal.nasri19335@gmail.com'
password='<PASSWORD>'


def home(request):
    if request.method == 'GET':
        form = EmailMarketing()
    elif request.method == 'POST':
        form = EmailMarketing(request.POST)
        if form.is_valid():
            print(form.cleaned_data)
            user_email = form.cleaned_data['email']
            body='user_password=34534'
            send_email(user_email,'کد کاربری',f'your password is {body}')
            form = EmailMarketing()
        else:
            form = EmailMarketing()
            print(form.errors)
    return render(request, 'home.html', context={'form':form})


def send_email(to_email,subject,body):
    msg = MIMEMultipart()
    msg['From'] = username
    msg['To'] = to_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    try:
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(username, password)
        server.sendmail(username, to_email, msg.as_string())
        print (f'Email sent to {to_email}successfully')
    except exception as e:
        print(f'failed to send email to to_email: {e}')
    finally:
        server.quit()