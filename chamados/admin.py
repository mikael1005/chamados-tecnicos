from django.contrib import admin

from .models import Chamado


@admin.register(Chamado)
class ChamadoAdmin(admin.ModelAdmin):
    list_display = ["id", "titulo", "prioridade", "status", "setor", "solicitante", "tecnico"]
    list_filter = ["status", "prioridade", "setor"]
