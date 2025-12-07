# Arquitetura – TR4CTION Agent V2

## Visão geral

- **Backend (FastAPI)** – Responsável pela API REST, autenticação, ingestão de documentos e orquestração das chamadas OpenAI.
- **RAG Engine** – Camada responsável por indexação e recuperação de contexto a partir dos materiais oficiais da trilha.
- **Frontend (Founder)** – Interface simples, focada em chat + configuração da startup.
- **Admin Panel (FCJ)** – Interface para o time FCJ gerenciar materiais, trilhas e startups.

## Backend

- `main.py` – Cria a app FastAPI, configura CORS e inclui os routers.
- `core/config.py` – Carrega variáveis de ambiente e configurações globais.
- `core/database.py` – Configuração do SQLAlchemy (pronto para PostgreSQL ou SQLite).
- `core/auth.py` – Funções JWT (criação e validação de tokens).
- `core/rag_engine.py` – Esqueleto da engine de RAG (a ser expandida).
- `services/openai_client.py` – Wrapper da Responses API OpenAI.
- `services/documents.py` – Funções para ingestão de materiais (PPTX/PDF/etc.).
- `api/agent.py` – Endpoint de chat principal do founder.
- `api/admin.py` – Endpoints administrativos (upload, estatísticas).
- `api/auth.py` – Endpoints de login e emissão de JWT (painel admin).
- `api/startups.py` – CRUD simplificado de startups (a evoluir).

## Frontend

HTML + CSS + JS simples, sem bundler, voltado para ser fácil de manter por qualquer dev.

## Admin Panel

Também em HTML + JS puro, mas já aponta para rotas administrativas do backend.
