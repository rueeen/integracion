from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

# Create your views here.
def home(request):
    return render(request, 'core/base.html')

@login_required
def contacto(request):
    if not request.user.is_authenticated:
        return redirect('login')
    
    return render(request, 'core/contacto.html')

@login_required
def product_list(request):
    if not request.user.is_authenticated:
        return redirect('login')
    
    if request.user.perfil.rol.nombre != 'Administrador':
        return redirect('401')
        
    return render(request, 'core/product_list.html')

def error_401(request):
    return render(request, 'core/errores/template_401.html')