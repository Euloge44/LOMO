from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from .forms import SignUpForm
from .models import User


def home(request):
    return render(request, 'client/home.html')


def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST, request.FILES)
        if form.is_valid():
            user: User = form.save(commit=False)
            user.email = form.cleaned_data['email']
            user.role = form.cleaned_data['role']
            user.phone_number = form.cleaned_data.get('phone_number', '')
            user.address = form.cleaned_data.get('address', '')
            if form.cleaned_data.get('avatar'):
                user.avatar = form.cleaned_data['avatar']
            user.save()
            login(request, user)
            messages.success(request, "Inscription réussie. Bienvenue !")
            return redirect('dashboard')
    else:
        form = SignUpForm()
    return render(request, 'client/signup.html', {'form': form})


@login_required
def dashboard(request):
    user: User = request.user
    if user.is_restaurant():
        return redirect('restaurant:dashboard')
    if user.is_delivery():
        return redirect('livreur:dashboard')
    if user.is_administrator():
        return redirect('administrator:dashboard')
    return render(request, 'client/dashboard_customer.html')
