from django.contrib.auth.models import User
from django.db import models

from empresa.models import Setor


class Perfil(models.Model):
    """Dados extras de cada usuário: o tipo de acesso e o setor onde trabalha."""

    TIPOS = [
        ("solicitante", "Solicitante"),
        ("tecnico", "Técnico de TI"),
        ("gestor", "Gestor de TI"),
    ]

    usuario = models.OneToOneField(User, on_delete=models.CASCADE, related_name="perfil")
    tipo = models.CharField(max_length=20, choices=TIPOS, default="solicitante")
    setor = models.ForeignKey(Setor, on_delete=models.PROTECT, related_name="funcionarios")

    def __str__(self):
        return f"{self.usuario.get_full_name() or self.usuario.username} ({self.get_tipo_display()})"
