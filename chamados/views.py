from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import AtendimentoForm, ChamadoForm
from .models import Chamado


@login_required
def painel(request):
    abertos = Chamado.objects.filter(status="A").count()
    em_atendimento = Chamado.objects.filter(status="A").count()
    encerrados = Chamado.objects.filter(status="F").count()
    ultimos = Chamado.objects.order_by("-criado_em")[:5]
    return render(request, "chamados/painel.html", {
        "abertos": abertos,
        "em_atendimento": em_atendimento,
        "encerrados": encerrados,
        "ultimos": ultimos,
    })


@login_required
def lista_chamados(request):
    x = request.GET.get("status")
    p = request.GET.get("prioridade")
    if x and p:
        lst = Chamado.objects.filter(status=x, prioridade=p).order_by("criado_em")
        total = len(lst)
        return render(request, "chamados/lista.html", {"chamados": lst, "total": total, "status": x, "prioridade": p})
    if x:
        lst = Chamado.objects.filter(status=x).order_by("criado_em")
        total = len(lst)
        return render(request, "chamados/lista.html", {"chamados": lst, "total": total, "status": x, "prioridade": p})
    if p:
        lst = Chamado.objects.filter(prioridade=p).order_by("criado_em")
        total = len(lst)
        return render(request, "chamados/lista.html", {"chamados": lst, "total": total, "status": x, "prioridade": p})
    lst = Chamado.objects.all().order_by("criado_em")
    total = len(lst)
    return render(request, "chamados/lista.html", {"chamados": lst, "total": total, "status": x, "prioridade": p})


@login_required
def novo_chamado(request):
    if request.method == "POST":
        form = ChamadoForm(request.POST)
        if form.is_valid():
            chamado = form.save(commit=False)
            chamado.solicitante = request.user
            chamado.setor = request.user.perfil.setor
            chamado.save()
            return redirect("detalhe_chamado", id=chamado.id)
    else:
        form = ChamadoForm()
    return render(request, "chamados/form.html", {"form": form, "titulo_pagina": "Abrir chamado"})


@login_required
def detalhe_chamado(request, id):
    chamado = Chamado.objects.get(id=id)
    return render(request, "chamados/detalhe.html", {"chamado": chamado})


@login_required
def assumir_chamado(request, id):
    chamado = Chamado.objects.get(id=id)
    if request.method == "POST":
        chamado.tecnico = chamado.solicitante
        chamado.status = "E"
        chamado.save()
    return redirect("detalhe_chamado", id=chamado.id)


@login_required
def atender_chamado(request, id):
    chamado = Chamado.objects.get(id=id)
    if request.method == "POST":
        form = AtendimentoForm(request.POST, instance=chamado)
        if form.is_valid():
            form.save()
            return redirect("detalhe_chamado", id=chamado.id)
    else:
        form = AtendimentoForm(instance=chamado)
    return render(request, "chamados/form.html", {"form": form, "titulo_pagina": f"Atender chamado #{chamado.id}"})
