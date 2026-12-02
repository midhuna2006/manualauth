from django.shortcuts import render,redirect
from .forms import SignupForm,LoginForm
from .models import User
from django.http import HttpResponse
from django.core.mail import send_mail
from django.conf import settings

# Create your views here.

def register(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            cleaned_username = form.cleaned_data['username']
            cleaned_password = form.cleaned_data['password']
            user = User(username=cleaned_username)
            user.set_password(cleaned_password)
            user.save()
            return redirect('login_view')
    else:
        form = SignupForm()
    return render(request, 'register.html', {'form': form})     
def dashboard(request):
    user_id = request.session.get('user_id')
    if not user_id: 
        return redirect(login_view)
    user = User.objects.get(id = user_id)
    print(user)
    return HttpResponse(f'Welcome, {user.username} to user dashboard')

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            cleaned_username = form.cleaned_data['username']
            cleaned_password = form.cleaned_data['password']
            try:
                user = User.objects.get(username=cleaned_username)
                if user.is_valid_password(cleaned_password):
                    request.session['user_id'] = user.id
                    return redirect('dashboard')
                else:
                    return render(request, 'login.html', {
                        'form': form,
                        'error': 'Invalid password'
                    })
            except User.DoesNotExist:
                return render(request, 'login.html', {
                    'form': form,
                    'error': 'Username does not exist'
                })
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    request.session.flush()
    return redirect(login_view)

def greet(request): 
    send_mail(
        subject='Welcome message',
        message='Welcome to our django app',
        from_email=settings.DEFAULT_FROM_MAIL,
        recipient_list=['midhunadaspattayil@gmail.com'],
        fail_silently=False
    )
    return HttpResponse('Email sent succesfully')
