
from datetime import timedelta
from django.shortcuts import render, redirect
from django.utils import timezone
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .forms import RegisterForm
from .models import Register
from testapp.utils import *

def home_view(request):
    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('login')

    try:
        user = Register.objects.get(id=user_id)
    except Register.DoesNotExist:
        request.session.flush()
        return redirect('login')

    return render(request, 'home.html', {
        'user': user
    })


def register_view(request):

    form = RegisterForm(request.POST or None)

    if form.is_valid():

        form.save()

        return redirect('login')

    return render(request, 'register.html', {
        'form': form
    })



@api_view(['GET', 'POST'])
def login_view(request):

    if request.method == 'POST':

        email = request.data.get('email')

        password = request.data.get('password')

        try:

            user = Register.objects.get(
                email=email,
                password=password
            )

            now = timezone.now()
            access_payload = {
                'token_type': 'access',
                'user_id': user.id,
                'email': user.email,
                'iat': int(now.timestamp()),
                'exp': int((now + timedelta(minutes=30)).timestamp()),
            }
            refresh_payload = {
                'token_type': 'refresh',
                'user_id': user.id,
                'iat': int(now.timestamp()),
                'exp': int((now + timedelta(days=7)).timestamp()),
            }

            request.session['user_id'] = user.id
            request.session['access'] = tokenforlogin(access_payload)
            request.session['refresh'] = tokenforlogin(refresh_payload)

            return redirect('home')

        except Register.DoesNotExist:

            return render(request, 'login.html', {
                'error': 'Invalid Email or Password'
            }, status=status.HTTP_401_UNAUTHORIZED)

    return render(request, 'login.html')


def logout_view(request):

    request.session.flush()

    return redirect('login')
