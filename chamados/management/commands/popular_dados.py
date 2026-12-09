"""
Cria dados fictícios para o sistema de chamados.

Uso:
    python manage.py popular_dados --aluno "Seu Nome"

O nome do aluno muda os chamados gerados: cada aluno recebe
uma base de dados um pouco diferente, com a mesma estrutura.
"""
import hashlib
import random
from datetime import timedelta

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from django.utils import timezone

from chamados.models import Chamado
from contas.models import Perfil
from empresa.models import Setor

SENHA = "senai123"

SETORES = [
    ("Administrativo", "2010"),
    ("Expedição", "2040"),
    ("Financeiro", "2020"),
    ("Produção", "2030"),
    ("Recursos Humanos", "2050"),
    ("TI", "2099"),
]

USUARIOS = [
    # usuario, nome, sobrenome, tipo, setor
    ("solicitante", "Ana", "Souza", "solicitante", "Produção"),
    ("diego", "Diego", "Alves", "solicitante", "Financeiro"),
    ("elisa", "Elisa", "Rocha", "solicitante", "Expedição"),
    ("fabio", "Fábio", "Costa", "solicitante", "Recursos Humanos"),
    ("tecnico", "Bruno", "Lima", "tecnico", "TI"),
    ("tecnico2", "Gustavo", "Nunes", "tecnico", "TI"),
    ("gestor", "Carla", "Mendes", "gestor", "TI"),
]

PROBLEMAS = [
    ("Computador não liga", "O computador da minha mesa não liga desde ontem."),
    ("Impressora travando papel", "A impressora do setor trava o papel em toda impressão."),
    ("Sem acesso à internet", "Nenhum site abre, mas a rede interna funciona."),
    ("Senha do e-mail expirada", "Não consigo entrar no e-mail, aparece senha expirada."),
    ("Monitor piscando", "O monitor fica piscando depois de alguns minutos de uso."),
    ("Sistema de estoque lento", "O sistema de estoque demora mais de 1 minuto para abrir."),
    ("Teclado com teclas falhando", "As teclas A, S e D não funcionam."),
    ("Instalar leitor de PDF", "Preciso de um leitor de PDF para abrir as notas fiscais."),
    ("Pasta da rede sumiu", "A pasta compartilhada do setor não aparece mais."),
    ("Ramal sem sinal", "O telefone do ramal está mudo."),
    ("Etiquetadora não imprime", "A etiquetadora da expedição não imprime os códigos de barras."),
    ("Novo funcionário sem usuário", "Funcionário novo começa segunda e ainda não tem usuário."),
    ("Planilha corrompida", "A planilha de controle não abre mais, diz que está corrompida."),
    ("Mouse sem fio parou", "O mouse sem fio parou de funcionar mesmo trocando a pilha."),
    ("Vírus no computador", "Apareceram janelas de propaganda sozinhas no computador."),
    ("Projetor da sala de reunião", "O projetor não reconhece o notebook."),
    ("Backup não executado", "O aviso de backup diz que a última cópia falhou."),
    ("Wi-Fi caindo", "A rede sem fio cai várias vezes por hora no galpão."),
    ("Câmera do notebook", "A câmera não funciona nas reuniões on-line."),
    ("Acesso ao sistema de ponto", "Não consigo registrar o ponto pelo sistema."),
]

SOLUCOES = [
    "Equipamento substituído e testado com o usuário.",
    "Configuração refeita e usuário orientado.",
    "Driver reinstalado; funcionamento normalizado.",
    "Senha redefinida e acesso confirmado.",
]


class Command(BaseCommand):
    help = "Cria setores, usuários e chamados fictícios para estudo."

    def add_arguments(self, parser):
        parser.add_argument("--aluno", default="SENAI", help="Seu nome (gera dados diferentes para cada aluno)")
        parser.add_argument("--recriar", action="store_true", help="Apaga os chamados e cria tudo de novo")

    def handle(self, *args, **opcoes):
        semente = int(hashlib.md5(opcoes["aluno"].strip().lower().encode()).hexdigest(), 16)
        sorteio = random.Random(semente)

        if Chamado.objects.exists() and not opcoes["recriar"]:
            self.stdout.write(self.style.WARNING(
                "Já existem chamados. Use --recriar para apagar e gerar de novo."))
            return
        Chamado.objects.all().delete()

        setores = {}
        for nome, ramal in SETORES:
            setores[nome], _ = Setor.objects.get_or_create(nome=nome, defaults={"ramal": ramal})

        if not User.objects.filter(username="admin").exists():
            User.objects.create_superuser("admin", "", SENHA, first_name="Administrador")
        admin = User.objects.get(username="admin")
        Perfil.objects.get_or_create(usuario=admin, defaults={"tipo": "gestor", "setor": setores["TI"]})

        usuarios = {}
        for login, nome, sobrenome, tipo, setor in USUARIOS:
            usuario, criado = User.objects.get_or_create(
                username=login, defaults={"first_name": nome, "last_name": sobrenome})
            if criado:
                usuario.set_password(SENHA)
                usuario.save()
            Perfil.objects.update_or_create(usuario=usuario, defaults={"tipo": tipo, "setor": setores[setor]})
            usuarios[login] = usuario

        solicitantes = [usuarios[login] for login, _, _, tipo, _ in USUARIOS if tipo == "solicitante"]
        tecnicos = [usuarios["tecnico"], usuarios["tecnico2"]]
        agora = timezone.now()

        for titulo, descricao in sorteio.sample(PROBLEMAS, 15):
            solicitante = sorteio.choice(solicitantes)
            status = sorteio.choice(["A", "A", "E", "F"])
            criado = agora - timedelta(days=sorteio.randint(0, 30), hours=sorteio.randint(0, 9))
            chamado = Chamado.objects.create(
                titulo=titulo,
                descricao=descricao,
                prioridade=sorteio.choice(["B", "M", "M", "A", "C"]),
                status=status,
                setor=solicitante.perfil.setor,
                solicitante=solicitante,
                tecnico=sorteio.choice(tecnicos) if status != "A" else None,
                solucao=sorteio.choice(SOLUCOES) if status == "F" else "",
                encerrado_em=criado + timedelta(hours=sorteio.randint(1, 48)) if status == "F" else None,
            )
            Chamado.objects.filter(id=chamado.id).update(criado_em=criado)

        self.stdout.write(self.style.SUCCESS(
            f"Dados criados para {opcoes['aluno']}: {Setor.objects.count()} setores, "
            f"{User.objects.count()} usuários e {Chamado.objects.count()} chamados. Senha de todos: {SENHA}"))
