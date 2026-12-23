import secrets
from django.shortcuts import render, redirect, get_object_or_404
from .models import User, EmailCode
from django.core.mail import send_mail
from django.contrib.auth import authenticate, login, logout
from django.utils import timezone
from datetime import timedelta


def send_code(user):
    code = str(secrets.randbelow(900000) + 100000)
    EmailCode.objects.create(code=code, user=user)

    send_mail(
        subject='Email Confirmation',
        message=f'Here is your code for confimring your email {code}',
        from_email=None,
        recipient_list=[user.email]
    )

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        password2 = request.POST.get('password2', '')

        error = None
        if not username or not password or not email:
            error = 'All fields are required'
        elif password!=password2:
            error = 'Passwords doesnt match'
        else:
            not_confirmed_users = User.objects.filter(is_active=False, last_login=None)
            not_confirmed_users.filter(username=username).delete()
            not_confirmed_users.filter(email=email).delete()

            if User.objects.filter(username=username).exists():
                error = 'This username is already taken'
            elif User.objects.filter(email=email).exists():
                error = 'This email is already taken'

            if error:
                return render(request, 'accounts/register.html',
                              {'error': error, 'username': username, 'email':email})

            user = User.objects.create_user(username=username, email=email, password=password2, is_active=False)

            send_code(user)
            return redirect('verify', user.pk)
        
    return render(request, 'accounts/register.html')

def verify_email(request, pk):
    user = get_object_or_404(User, pk=pk, is_active=False, last_login=None)
    email_code = user.codes.last()

    if request.method == 'POST':
        email_code.tries += 1
        email_code.save()
        error = None
        if timezone.now() - email_code.created_at > timedelta(minutes=10):
            error = 'The time for this code passed try resend code'
        elif email_code.tries > 5:
            error = 'The attempt are to much try resend code'
        elif email_code.code != request.POST.get('code', '').strip():
            error = 'Wrong code'

        if error:
            return render(request, 'accounts/verify.html', {'error': error, 'pk': pk})

        user.is_active = True
        user.save()
        login(request, user=user)
        return redirect('home')    
    return render(request, 'accounts/verify.html', {'pk': pk})
    
def resend_code(request, pk):
    user = get_object_or_404(User, pk=pk, is_active=False, last_login=None)
    if request.method == 'POST':
        send_code(user)
    return redirect('verify', pk)








def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        error = None
        if not username or not password:
            error = 'All fields are requiired'

        user = authenticate(request, username=username, password=password)

        if not user:
            error = 'Wrong login or password or email is not confirm '
        else:
            login(request, user=user)
            return  redirect('home')
        if error:
            return render(request, 'accounts/login.html', {'error': error, 'username': username})

    return render(request, 'accounts/login.html')



def logout_view(request):
    if request.method == 'POST':
        logout(request)

    return redirect('login')