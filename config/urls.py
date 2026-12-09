"""Rotas principais do projeto: cada app cuida das próprias URLs."""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("contas/", include("contas.urls")),
    path("", include("chamados.urls")),
]
