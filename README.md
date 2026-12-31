# Gerador de Playlists API

API em desenvolvimento para transformar solicitações de músicas em playlists, com a proposta de permitir que o usuário informe o que deseja ouvir e, futuramente, confirme uma seleção de vídeos antes da criação da playlist no YouTube.

O projeto está sendo construído com foco em uma API REST que pode atender aplicações web, mobile ou outras interfaces que precisem oferecer esse fluxo de criação de playlists.

## Navegação

- [Visão geral](#visão-geral)
- [Como executar](#como-executar)
  - [Pré-requisitos](#1-pré-requisitos)
  - [Baixar o projeto](#2-baixar-o-projeto)
  - [Criar e ativar o ambiente virtual](#3-criar-e-ativar-o-ambiente-virtual)
  - [Instalar as dependências](#4-instalar-as-dependências)
  - [Configurar as variáveis de ambiente](#5-configurar-as-variáveis-de-ambiente)
  - [Aplicar as migrações](#6-aplicar-as-migrações)
  - [Iniciar a API](#7-iniciar-a-api)
- [Como utilizar](#como-utilizar)
  - [Exemplo: cadastrar usuário](#exemplo-cadastrar-usuário)
- [Rotas e operações](#rotas-e-operações)
  - [Regras observadas](#regras-observadas)
- [Tecnologias e recursos](#tecnologias-e-recursos)
- [Limitações e estado do desenvolvimento](#limitações-e-estado-do-desenvolvimento)
- [Estrutura do projeto](#estrutura-do-projeto)

## Visão geral

| O que resolve | Como executar | Tecnologias |
| --- | --- | --- |
| Estrutura uma API para receber solicitações de usuários e evoluir para a geração de playlists a partir de preferências musicais. | Configure o PostgreSQL e as variáveis de ambiente, instale as dependências e inicie o FastAPI. | Python, FastAPI, Pydantic, SQLAlchemy, Alembic e PostgreSQL. |

> **Estado atual:** a API disponibiliza operações básicas de usuários e uma verificação de saúde que também testa a conexão com o banco. O fluxo completo de interpretação musical, prévia e criação de playlists ainda está em desenvolvimento.

## Como executar

### 1. Pré-requisitos

- Python instalado.
- PostgreSQL instalado e em execução.
- Git para clonar o repositório.

### 2. Baixar o projeto

```bash
git clone https://github.com/MatheusEugenio/gerador-playlist-api.git
cd gerador-playlist-api
```

### 3. Criar e ativar o ambiente virtual

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Linux ou macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 5. Configurar as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto. O arquivo `.env.example` ainda não possui um modelo preenchido; configure as variáveis exigidas pela aplicação:

```env
DB_URL=postgresql+psycopg://usuario:senha@localhost:5432/nome_do_banco
DB_NAME=nome_do_banco
ENVIRONMENT=development
API_KEY=sua_chave_de_configuracao
```

Ajuste usuário, senha, host, porta e nome do banco conforme sua instalação. Não compartilhe o arquivo `.env` nem envie credenciais para o repositório.

### 6. Aplicar as migrações

Com o banco criado e a variável `DB_URL` configurada, execute:

```bash
alembic upgrade head
```

### 7. Iniciar a API

```bash
uvicorn app.main:app --reload
```

Por padrão, a aplicação fica disponível em:

- API: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Como utilizar

A documentação interativa do Swagger permite consultar e executar as rotas disponíveis. Também é possível enviar requisições com ferramentas como Postman, Insomnia ou `curl`.

### Exemplo: cadastrar usuário

**Requisição**

```http
POST /users/
Content-Type: application/json
```

```json
{
  "name": "Maria Silva",
  "email": "maria@example.com"
}
```

**Resposta esperada — 201 Created**

```json
{
  "name": "Maria Silva",
  "email": "maria@example.com",
  "created_at": "2026-12-30T20:00:00Z"
}
```

O valor de `created_at` é gerado pelo banco de dados. O exemplo é ilustrativo.

## Rotas e operações

| Método | Rota | Descrição | Respostas principais |
| --- | --- | --- | --- |
| GET | `/healths/` | Verifica a disponibilidade da API e a conexão com o banco. | `200`, `503` |
| GET | `/users` | Lista os usuários cadastrados. | `200` |
| POST | `/users/` | Cadastra um usuário. | `201`, `400`, `409`, `500` |

### Regras observadas

- Nome e e-mail são obrigatórios, com tamanho entre 3 e 100 caracteres.
- O e-mail deve ser único.
- O cadastro retorna conflito (`409`) quando o e-mail já está cadastrado.
- A listagem e o cadastro utilizam o PostgreSQL.

## Tecnologias e recursos

- **Python:** linguagem da aplicação.
- **FastAPI:** construção da API REST e documentação OpenAPI automática.
- **Pydantic:** validação e estruturação dos dados de entrada e saída.
- **SQLAlchemy:** mapeamento objeto-relacional e acesso ao banco.
- **Alembic:** controle e aplicação de migrações.
- **PostgreSQL:** banco de dados relacional.
- **Google API Client e Google Auth:** dependências presentes no projeto para integrações previstas com serviços Google.

## Limitações e estado do desenvolvimento

O repositório ainda está em construção. No estado atual:

- As rotas disponíveis são as de verificação de saúde e gerenciamento básico de usuários.
- A interpretação de solicitações musicais, a busca de vídeos, a prévia e a criação de playlists ainda não estão disponíveis como fluxo funcional na API.
- A autenticação OAuth com Google e a integração operacional com o YouTube ainda não estão expostas nas rotas atuais.
- Embora existam modelos e schemas relacionados a playlists, sua presença não significa que o fluxo de geração já esteja implementado.
- A configuração exige as variáveis de ambiente listadas acima; o arquivo `.env.example` precisa ser preenchido para facilitar a configuração inicial.
- Não há, neste momento, uma suíte de testes automatizados documentada neste repositório.

## Estrutura do projeto

```text
app/
├── api/v1/endpoints/   # Rotas da API
├── core/               # Configurações
├── db/                 # Conexão e sessões do banco
├── models/             # Modelos SQLAlchemy
├── repositories/       # Operações de persistência
├── schemas/            # Schemas Pydantic
└── main.py             # Inicialização da aplicação
migrations/             # Migrações do Alembic
requirements.txt        # Dependências
```

---

Para acompanhar o que está sendo desenvolvido e as próximas etapas, consulte as [Issues do projeto](https://github.com/MatheusEugenio/gerador-playlist-api/issues).
