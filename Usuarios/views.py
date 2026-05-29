from django.shortcuts import render
from django.http import HttpResponse
from .models import Usuario
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.contrib import messages
from django.shortcuts import redirect
from hashlib import sha256

# Create your views here.

def home(request):
    return render(request, 'home.html')


def login(request):
    if request.session.get('usuario_id'):
        return redirect('home')
    return render(request, 'login.html', {'email': '', 'errors': {}})


def cadastro(request):
    if request.session.get('usuario_id'):
        return redirect('home')
    return render(request, 'cadastro.html', {'name': '', 'email': '', 'errors': {}})


def valida_cadastro(request):
    if request.method != 'POST':
        return HttpResponse('Método não permitido.', status=405)
    if request.session.get('usuario_id'):
        return redirect('home')
    
    
    name = request.POST.get('name', '')
    email = request.POST.get('email', '')
    password = request.POST.get('password', '')
    errors = {}

    if len(name.strip()) == 0:
        errors['name'] = 'O nome não pode ser vazio.'
    elif len(name) < 3:
        errors['name'] = 'O nome deve conter pelo menos 3 caracteres.'

    if len(email.strip()) == 0:
        errors['email'] = 'O email não pode ser vazio.'

    if len(password.strip()) == 0:
        errors['password'] = 'A senha não pode ser vazia.'
    elif len(password) < 8:
        errors['password'] = 'A senha deve conter pelo menos 8 caracteres.'

    if errors:
        return render(request, 'cadastro.html', {'name': name, 'email': email, 'errors': errors})

    if Usuario.objects.filter(email=email).exists():
        errors['email'] = 'Email já cadastrado.'
        return render(request, 'cadastro.html', {'name': name, 'email': email, 'errors': errors})

    senha = sha256(password.encode()).hexdigest()
    usuario = Usuario(name=name, email=email, password=senha)
    usuario.save()

    messages.success(request, 'Cadastro realizado com sucesso. Faça login para continuar.')
    return redirect('login')

def valida_login(request):

    if request.method != 'POST':
        return HttpResponse('Método não permitido.', status=405)
    if request.session.get('usuario_id'):
        return redirect('home')

    email = request.POST.get('email', '')
    password = request.POST.get('password', '')
    errors = {}

    if len(email.strip()) == 0:
        errors['email'] = 'O email não pode ser vazio.'

    if len(password.strip()) == 0:
        errors['password'] = 'A senha não pode ser vazia.'

    if errors:
        return render(request, 'login.html', {'email': email, 'errors': errors})

    senha = sha256(password.encode()).hexdigest()
    try:
        usuario = Usuario.objects.get(email=email, password=senha)
        request.session['usuario_id'] = usuario.id
        request.session['usuario_name'] = usuario.name
        messages.success(request, f'Bem-vindo, {usuario.name}!')
        return redirect('home')
    except Usuario.DoesNotExist:
        errors['general'] = 'Email ou senha inválidos.'
        return render(request, 'login.html', {'email': email, 'errors': errors})

def sair(request):
    request.session.flush()
    messages.success(request, 'Você foi embora da sua conta.')
    return redirect('home')
    
    