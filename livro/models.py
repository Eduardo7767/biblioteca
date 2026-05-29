from django.db import models
from django.utils import timezone
from django.core.exceptions import ValidationError
from Usuarios.models import Usuario


# Create your models here.

class Categoria(models.Model):
    nome = models.CharField(max_length=50, default='Sem categoria')
    descrição = models.TextField(blank=True, null=True)
    def __str__(self):
        return self.nome

class Livro(models.Model):
    nome = models.CharField(max_length=100, default='Sem título')
    autor = models.CharField(max_length=50, default='Desconhecido')
    co_autor = models.CharField(max_length=50, blank=True, null=True)
    ano_publicacao = models.IntegerField(default=0)
    data_cadastro = models.DateTimeField(default=timezone.now)
    emprestado = models.BooleanField(default=False)
    nome_emprestimo = models.CharField(max_length=100, blank=True, null=True)
    inicio_emprestimo = models.DateTimeField(blank=True, null=True)
    fim_emprestimo = models.DateTimeField(blank=True, null=True)
    isbn = models.CharField(max_length=20, default='')
    tempo_emprestimo = models.DateTimeField(blank=True, null=True)
    categoria = models.ForeignKey(Categoria, on_delete=models.DO_NOTHING, null=True, blank=True)
    usuario = models.ForeignKey(Usuario, on_delete=models.DO_NOTHING, null=True, blank=True)
    

    def clean(self):
        super().clean()
        if self.inicio_emprestimo and self.fim_emprestimo:
            if self.fim_emprestimo <= self.inicio_emprestimo:
                raise ValidationError({
                    'fim_emprestimo': 'A data de fim deve ser posterior à data de início.'
                })

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nome
    
