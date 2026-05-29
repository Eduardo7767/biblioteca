from django.urls import path
from . import views

urlpatterns = [
    path('cadastrar/', views.cadastrar_livro, name='cadastrar_livro'),

    path('listar/', views.listar_livros, name='listar_livros'),

    path('editar/<int:id>/', views.editar_livro, name='editar_livro'),

    path('excluir/<int:id>/', views.excluir_livro, name='excluir_livro'),

    path('home/', views.home, name='home'),

]