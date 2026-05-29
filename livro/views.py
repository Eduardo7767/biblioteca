from django.shortcuts import render, redirect
from django.http import HttpResponse
from functools import wraps
from Usuarios.models import Usuario
from .models import Livro, Categoria


# Decorator que redireciona usuários não autenticados para 'home'
def login_required_home(view_func):
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        if not request.session.get('usuario_id'):
            livros = Livro.objects.all()
            categorias = Categoria.objects.all()
            return redirect('home.html ,', {'livros': livros, 'categorias': categorias})
        return view_func(request, *args, **kwargs)
    return _wrapped


def home(request):
    return render(request, 'home.html')


@login_required_home
def cadastrar_livro(request):
    return HttpResponse("Olá — você está na página de cadastro de livros")


@login_required_home
def listar_livros(request):
    return HttpResponse("Página de listagem de livros")


@login_required_home
def editar_livro(request, id):
    return HttpResponse(f"Editar livro id={id}")


@login_required_home
def excluir_livro(request, id):
    return HttpResponse(f"Excluir livro id={id}")