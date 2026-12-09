from django.contrib.auth.models import User
from django.db import models

from empresa.models import Setor


class Chamado(models.Model):
    """Um pedido de suporte técnico aberto por um funcionário."""

    PRIORIDADES = [
        ("B", "Baixa"),
        ("M", "Média"),
        ("A", "Alta"),
        ("C", "Crítica"),
    ]
    STATUS = [
        ("A", "Aberto"),
        ("E", "Em atendimento"),
        ("F", "Encerrado"),
    ]

    titulo = models.CharField(max_length=100)
    descricao = models.TextField()
    prioridade = models.CharField(max_length=1, choices=PRIORIDADES, default="M")
    status = models.CharField(max_length=1, choices=STATUS, default="A")
    setor = models.ForeignKey(Setor, on_delete=models.PROTECT, related_name="chamados")
    solicitante = models.ForeignKey(User, on_delete=models.PROTECT, related_name="chamados_abertos")
    tecnico = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True, related_name="chamados_atendidos"
    )
    solucao = models.TextField(blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)
    encerrado_em = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"#{self.id} {self.titulo}"
