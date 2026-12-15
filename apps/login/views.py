from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.models import User
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils.http import url_has_allowed_host_and_scheme


def index(request):
    if request.user.is_authenticated:
        return redirect('home')

    next_url = request.POST.get('next') or request.GET.get('next')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)
            if next_url and url_has_allowed_host_and_scheme(
                url=next_url,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure(),
            ):
                return redirect(next_url)
            return redirect('home')

        return render(request, 'index.html', {
            'error': 'Nome do usuário ou senha inválidos.',
            'next': next_url,
        })

    return render(request, 'index.html', {'next': next_url})


def novo_usuario(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name', '').strip().title()
        last_name = request.POST.get('last_name', '').strip().title()
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        if not username or not password:
            return render(request, 'novo_usuario.html', {
                'error': 'Preencha usuário e senha.'
            })

        if password != confirm_password:
            return render(request, 'novo_usuario.html', {
                'error': 'As senhas não são iguais.'
            })

        if User.objects.filter(username__iexact=username).exists():
            return render(request, 'novo_usuario.html', {
                'error': 'Este usuário já está cadastrado.'
            })

        User.objects.create_user(
            first_name=first_name,
            last_name=last_name,
            username=username,
            email=email,
            password=password,
        )
        return redirect('novo_usuario_sucesso')

    return render(request, 'novo_usuario.html')


def novo_usuario_sucesso(request):
    return render(request, 'novo_usuario_sucesso.html')


def logout(request):
    auth_logout(request)
    return redirect(reverse('index'))