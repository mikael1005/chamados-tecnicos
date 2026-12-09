from django.urls import path

from . import views

urlpatterns = [
    path("", views.painel, name="painel"),
    path("chamados/", views.lista_chamados, name="lista_chamados"),
    path("chamados/novo/", views.novo_chamado, name="novo_chamado"),
    path("chamados/<int:id>/", views.detalhe_chamado, name="detalhe_chamado"),
    path("chamados/<int:id>/assumir/", views.assumir_chamado, name="assumir_chamado"),
    path("chamados/<int:id>/atender/", views.atender_chamado, name="atender_chamado"),
]
