from django.urls import path
 
from . import views

urlpatterns = [
    path('login/', views.login, name='login'),
    path('cadastro/', views.cadastro, name='cadastro'),
    path('cadastro-valido/', views.valida_cadastro, name='cadastro-valido'),
    path('home/', views.home, name='home'),
    path('valida-login/', views.valida_login, name='valida-login'),
    path('sair/', views.sair, name='sair')
]


