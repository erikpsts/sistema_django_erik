from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout


# Create your views here.
# REVIEW: revisar o if abaixo
def index(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username','').strip()
        password = request.POST.get('password','')
        user = authenticate(request,username=username,password=password)

        if user is not None:
            auth_login(request,user)
            return redirect('home')
        return render(request, 'index.html',{
            'error': "Nome do usuário ou senha inválidos."
        })
    return render(request, 'index.html')

def novo_usuario(request):
    if request.method == 'POST':
        first_name= request.POST.get('first_name','').strip().title()
        last_name = request.POST.get('last_name','').strip().title()
        username = request.POST.get('username','').strip().title()
        email = request.POST.get('email','').strip().title()
        password = request.POST.get('password','').strip()
        confirm_password = request.POST.get('confirm_password','')
        if password != confirm_password:
            return render(request, 'novo_usuario.html',{
                'error':"As senhas não são iguais."
                })
        if User.objects.filter(username=username).exists():
            return render(request, 'novo_usuario.html',{
                'error':"Este usuário já está cadastrado."
            })

        User.objects.create_user(
            first_name=first_name,
            last_name=last_name,
            username=username,
            email=email,
            password=password
        )
        return redirect('novo_usuario_sucesso')
    return render(request, 'novo_usuario.html')

def novo_usuario_sucesso(request):
    return render(request, 'novo_usuario_sucesso.html')

def logout(request):
    auth_logout(request)
    return redirect('index')