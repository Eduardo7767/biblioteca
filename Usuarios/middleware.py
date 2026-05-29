from django.shortcuts import redirect


class RedirectAuthenticatedMiddleware:
    """Redireciona usuários autenticados longe de páginas de login/cadastro.

    Verifica `request.session['usuario_id']`. Se existir e a requisição for para
    uma rota de autenticação, redireciona para a `home`.
    """

    AUTH_PATHS = {
        '/login/',
        '/cadastro/',
        '/valida-login/',
        '/cadastro-valido/',
    }

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.session.get('usuario_id') and request.path in self.AUTH_PATHS:
            return redirect('home')
        return self.get_response(request)
