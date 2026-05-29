from django.contrib import admin

from Usuarios.models import Usuario

# Register your models here.

admin.site.site_header = "Administração da Biblioteca"
admin.site.site_title = "Administração da Biblioteca"
admin.site.index_title = "Bem-vindo à Administração da Biblioteca"
@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    readonly_fields = ('email', 'name', 'password')
 