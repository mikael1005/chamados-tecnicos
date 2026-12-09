from django.db import models


class Setor(models.Model):
    """Setor da empresa (Produção, Financeiro, TI...)."""

    nome = models.CharField(max_length=60, unique=True)
    ramal = models.CharField(max_length=10, blank=True)

    class Meta:
        verbose_name_plural = "setores"
        ordering = ["nome"]

    def __str__(self):
        return self.nome
