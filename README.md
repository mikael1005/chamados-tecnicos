# Sistema de Chamados Técnicos — Metalúrgica Horizonte

Sistema web em Django para os funcionários da Metalúrgica Horizonte pedirem suporte ao setor de TI.
Um funcionário abre um chamado, um técnico assume e atende, e o chamado é encerrado com a solução registrada.

> Você foi "contratado" para manter e evoluir este sistema. Ele já funciona, mas está incompleto
> e tem problemas. A cada aula você recebe uma demanda nova.

## Como rodar no computador do laboratório (Git Bash)

```bash
# 1. Entrar na pasta do projeto
cd chamados-tecnicos

# 2. Criar e ativar o ambiente virtual
python -m venv venv
source venv/Scripts/activate

# 3. Instalar as dependências
pip install -r requirements.txt

# 4. Criar o banco de dados
python manage.py migrate

# 5. Gerar os dados de teste (use o SEU nome)
python manage.py popular_dados --aluno "Seu Nome Completo"

# 6. Subir o servidor
python manage.py runserver
```

Abra **http://127.0.0.1:8000** no navegador.

## Usuários de teste

Senha de todos: `senai123`

| Usuário | Nome | Perfil | Setor |
|---|---|---|---|
| `solicitante` | Ana Souza | Solicitante | Produção |
| `diego` | Diego Alves | Solicitante | Financeiro |
| `elisa` | Elisa Rocha | Solicitante | Expedição |
| `fabio` | Fábio Costa | Solicitante | Recursos Humanos |
| `tecnico` | Bruno Lima | Técnico de TI | TI |
| `tecnico2` | Gustavo Nunes | Técnico de TI | TI |
| `gestor` | Carla Mendes | Gestor de TI | TI |
| `admin` | Administrador | Gestor (acesso ao /admin) | TI |

## Demanda 01 — Mapa da arquitetura

**Responsável:** _Mikael Gomes Rodrigues_

### 1. Apps do projeto

| App | O que ela guarda ou faz |
|---|---|
| `empresa` | Onde se encontram as informações da empresa e dos setores. |
| `contas` | Onde se encontram as contas dos usuários e suas permissões de acesso. |
| `chamados` | Onde se encontra todas as configurações e rotas do aplicativo chamados |

### 2. Caminho de cada página

| Página (URL) | Arquivo de URLs | Função na view | Model(s) usados | Template |
|---|---|---|---|---|
| `/chamados/` | chamados/urls.py | lista_chamados | Chamado | templates/chamados/lista.html |
| `/chamados/novo/` | chamados/urls.py | novo_chamado | Chamado | templates/chamados/novo.html |
| `/` (painel) | config/urls.py | painel | Chamado | templates/chamados/painel.html |
| `/chamados/<id>/` |chamados/urls.py|detalhe_chamado| Chamado | templates/chamados/detalhe.html |

### 3. Perguntas

1. Qual arquivo diz ao Django que as apps `empresa`, `contas` e `chamados` fazem parte do projeto?

   O arquivo config/settings.py, dentro dE config INSTALLED_APPS lá deve constar os nomes dos três arquivos.

2. Por que o model `Chamado` tem dois campos ligados ao model `User` (`solicitante` e `tecnico`)?

   Porque um campo mostra quem abriu o chamado e o outro mostra o técnico responsável pelo atendimento do chamado.

3. Em qual arquivo fica o cabeçalho azul que aparece em todas as páginas?

   No arquivo de template base, templates/base.html.

4. Você percebeu algo estranho no sistema enquanto navegava? Anote aqui (vamos usar na próxima aula).

   Quando entramos como tecnico lá nos chamados não estava aparecendo o nome do tecnico mais sim do solicitante. Quando entramos como gestor e iamos em um chamado já encerrado não estava aparecendo a data que foi finalizada aquele chamado.