# TR4CTION Agent V2 – FCJ Venture Builder

[![Deploy Status](https://img.shields.io/badge/deploy-ready-brightgreen)]()
[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)]()
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115.0-009688.svg)]()
[![License](https://img.shields.io/badge/license-MIT-blue.svg)]()

Agente de IA avançado para apoiar founders na trilha de Marketing da FCJ Venture Builder.

🔗 **Repositório:** [github.com/lucasptrolesi-ai/Agente-Tr4ction](https://github.com/lucasptrolesi-ai/Agente-Tr4ction)

---

## 📚 Documentação

- **[📖 Instalação](docs/INSTALACAO.md)** - Setup local passo a passo
- **[🏗️ Arquitetura](docs/ARQUITETURA.md)** - Visão técnica do sistema
- **[👥 Guia de Uso](docs/GUIA_DE_USO.md)** - Como usar o sistema
- **[🚀 Deploy](docs/DEPLOY.md)** - Deploy em AWS + Vercel
- **[🤝 Contribuindo](CONTRIBUTING.md)** - Como contribuir

---

## 🎯 Estrutura do Projeto

```
Tr4ction_Agent_V2/
├── backend/              # API FastAPI + RAG + OpenAI
│   ├── api/             # Routers (agent, admin, auth, etc.)
│   ├── core/            # Config, auth, database, RAG
│   ├── services/        # OpenAI client, document processing
│   ├── main.py          # Entry point
│   └── requirements.txt
├── frontend/            # Interface do founder (HTML/CSS/JS)
├── admin-panel/         # Painel FCJ (upload de materiais)
├── docs/                # Documentação completa
└── data/                # Database + materiais (gitignored)
```

---

## ⚡ Quick Start

### 1. Clone o repositório
```bash
git clone https://github.com/lucasptrolesi-ai/Agente-Tr4ction.git
cd Agente-Tr4ction
```

### 2. Configure o backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
# ou source venv/bin/activate  # Linux/Mac

pip install -r requirements.txt
cp .env.example .env
# Edite .env com suas credenciais (OPENAI_API_KEY, ADMIN_PASSWORD, etc.)
```

### 3. Rode o backend
```bash
uvicorn main:app --reload
# Backend disponível em http://127.0.0.1:8000
```

### 4. Rode o frontend (novo terminal)
```bash
cd frontend
python -m http.server 5500
# Frontend em http://localhost:5500
```

### 5. Rode o admin panel (novo terminal)
```bash
cd admin-panel
python -m http.server 5501
# Admin em http://localhost:5501
```

---

## 🔑 Variáveis de Ambiente Obrigatórias

Configure no arquivo `backend/.env`:

```bash
# OpenAI
OPENAI_API_KEY=sk-proj-xxxxxxxxx
OPENAI_MODEL=gpt-5.1-mini

# Admin
ADMIN_USERNAME=fcj_admin
ADMIN_PASSWORD=sua-senha-segura-aqui

# JWT
JWT_SECRET=chave-secreta-longa-e-aleatoria

# CORS (produção)
ALLOWED_ORIGINS=https://seu-frontend.vercel.app,https://admin.seu-dominio.com

# Database (opcional - default é SQLite)
DATABASE_URL=sqlite:///./data/tr4ction.db
```

> ⚠️ **Produção:** Use AWS Secrets Manager ou variáveis de ambiente da plataforma

---

## 🚀 Deploy para Produção

### Backend (AWS Lambda)
```bash
# Ver guia completo em docs/DEPLOY.md
serverless deploy --stage production
```

### Frontend (Vercel)
```bash
vercel --prod
```

Detalhes completos: **[docs/DEPLOY.md](docs/DEPLOY.md)**

---

## 🛠️ Tecnologias

**Backend:**
- FastAPI (API REST)
- OpenAI API (GPT-5.1)
- SQLAlchemy (ORM)
- JWT (Autenticação)
- Sentence Transformers (RAG - planejado)

**Frontend:**
- Vanilla JavaScript (sem frameworks)
- HTML5 + CSS3
- Fetch API

**Deploy:**
- AWS Lambda + API Gateway (backend)
- Vercel (frontend)
- AWS RDS PostgreSQL (database)
- AWS S3 (armazenamento de materiais)

---

## 📊 Funcionalidades

✅ **Chat inteligente** com agente de marketing  
✅ **RAG Engine** para contexto dos materiais FCJ  
✅ **Upload de materiais** (admin)  
✅ **Autenticação JWT**  
✅ **Sugestões de templates**  
✅ **Export CSV** de templates preenchidos  
🔄 **Embeddings semânticos** (em desenvolvimento)  

---

## 🤝 Contribuindo

Contribuições são bem-vindas! Por favor, leia [CONTRIBUTING.md](CONTRIBUTING.md) para detalhes sobre:
- Setup de desenvolvimento
- Padrões de código
- Git workflow
- Como submeter PRs

---

## 📝 License

Este projeto está sob a licença MIT. Veja [LICENSE](LICENSE) para mais detalhes.

---

## 👥 Equipe

**Desenvolvido por:** FCJ Venture Builder Team  
**Maintainer:** [@lucasptrolesi-ai](https://github.com/lucasptrolesi-ai)

---

## 📞 Suporte

- 🐛 **Bugs:** [Abra uma issue](https://github.com/lucasptrolesi-ai/Agente-Tr4ction/issues)
- 💡 **Features:** [Sugira melhorias](https://github.com/lucasptrolesi-ai/Agente-Tr4ction/issues)
- 📧 **Contato:** Através das issues do GitHub
