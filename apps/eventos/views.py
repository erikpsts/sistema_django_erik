from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import EventoForm
from .models import Evento


@login_required
def home(request):
    eventos = Evento.objects.all()
    return render(request, 'home.html', {'eventos': eventos})


@login_required
def novo_evento(request):
    if request.method == "POST":
        form = EventoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("novo_evento_sucesso")
    else:
        form = EventoForm()
    return render(request, 'novo_evento.html', {'form': form})


@login_required
def novo_evento_sucesso(request):
    return render(request, "novo_evento_sucesso.html")


@login_required
def alterar_evento(request, codigo_evento):
    evento = get_object_or_404(Evento, codigo_evento=codigo_evento)
    if request.method == "POST":
        form = EventoForm(request.POST, instance=evento)
        if form.is_valid():
            form.save()
            return redirect("alterar_evento_sucesso")
    else:
        form = EventoForm(instance=evento)
    return render(request, 'alterar_evento.html', {
        'form': form,
        'evento': evento,
    })


@login_required
def alterar_evento_sucesso(request):
    return render(request, "alterar_evento_sucesso.html")


@login_required
@require_POST
def excluir_evento(request, codigo_evento):
    evento = get_object_or_404(Evento, codigo_evento=codigo_evento)
    evento.delete()
    return redirect('home')