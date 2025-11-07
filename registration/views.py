from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth. forms import AuthenticationForm
from .forms import RegistrationForm
from django.contrib.auth import login, logout
from .models import Perfil
from django.contrib import messages

# Create your views here.
def login_view(request):
    if request.user.is_authenticated:
        return redirect('perfil')
    
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            # Crear el perfil asociado al user de django
            perfil, created = Perfil.objects.get_or_create(usuario = user)
            login(request, user)
            messages.success(request, 'Exito')
            return redirect('perfil')
        messages.error(request, 'Error')
    else:
        form = AuthenticationForm()
    return render(request, 'registration/login.html', {'form':form})

def registration_view(request):
    if request.method == 'POST':
        print('Entrando a crear usuario')
        form = RegistrationForm(request.POST or None)
        if form.is_valid():
            form.save()
            print('Formulario valido')
            messages.success(request, 'Exito')
            return redirect('login')
        print('Formulario invalido')
        messages.error(request, 'Error')
    else:
        form = RegistrationForm()
    return render(request, 'registration/register.html', {'form':form})

def perfil_view(request):
    perfil = get_object_or_404(Perfil, usuario=request.user)
    return render(request, 'registration/profile.html', {'perfil':perfil})

def logout_view(request):
    logout(request)
    return redirect('login')