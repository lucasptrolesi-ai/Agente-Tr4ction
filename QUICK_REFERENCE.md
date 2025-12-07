# 🚀 Quick Reference - TR4CTION Agent V2

## 📋 Comandos Essenciais

### Desenvolvimento Local

```bash
# 1. Ativar ambiente virtual
cd backend
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# 2. Instalar dependências
pip install -r requirements.txt

# 3. Configurar .env
cp .env.example .env
# Edite .env com suas credenciais

# 4. Rodar backend
uvicorn main:app --reload

# 5. Rodar frontend (novo terminal)
cd frontend
python -m http.server 5500

# 6. Rodar admin (novo terminal)
cd admin-panel
python -m http.server 5501
```

---

## 🌐 URLs Locais

- **Backend API:** http://127.0.0.1:8000
- **API Docs:** http://127.0.0.1:8000/docs
- **Frontend:** http://localhost:5500
- **Admin Panel:** http://localhost:5501

---

## 🔐 Credenciais Padrão (Dev)

Configure no `.env`:
```bash
ADMIN_USERNAME=fcj_admin
ADMIN_PASSWORD=sua-senha-aqui
```

---

## 📡 Endpoints Principais

### Agent
```bash
POST /agent/ask
Body: {
  "startup_id": "MinhaStartup",
  "step": "icp",
  "history": [],
  "user_input": "Como definir meu ICP?"
}
```

### Admin (requer JWT)
```bash
POST /admin/upload-materials
Headers: Authorization: Bearer {token}
Body: FormData com arquivos
```

### Auth
```bash
POST /auth/login
Body: {
  "username": "fcj_admin",
  "password": "sua-senha"
}
Response: { "access_token": "...", "token_type": "bearer" }
```

---

## 🧪 Testar API

```bash
# Health check
curl http://127.0.0.1:8000/health

# Login
curl -X POST http://127.0.0.1:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"fcj_admin","password":"sua-senha"}'

# Chat (com token se protegido)
curl -X POST http://127.0.0.1:8000/agent/ask \
  -H "Content-Type: application/json" \
  -d '{
    "startup_id": "Test",
    "step": "todas",
    "history": [],
    "user_input": "Olá!"
  }'
```

---

## 🐛 Troubleshooting Rápido

### Backend não inicia
```bash
# Verificar Python
python --version  # Deve ser 3.11+

# Verificar .env
cat backend/.env  # Linux/Mac
type backend\.env  # Windows

# Verificar dependências
pip list | grep fastapi
```

### Frontend não conecta ao backend
1. Verifique se backend está rodando (http://127.0.0.1:8000/health)
2. Verifique CORS no `main.py`
3. Abra DevTools → Console para ver erros

### "OPENAI_API_KEY não configurada"
```bash
# Edite backend/.env e adicione:
OPENAI_API_KEY=sk-proj-sua-chave-aqui
```

### Upload falha
1. Verifique extensão do arquivo (deve ser .pdf, .pptx, etc.)
2. Verifique tamanho (max 50MB)
3. Verifique autenticação JWT

---

## 📦 Estrutura de Arquivos Importante

```
backend/
├── .env              ← Configure suas secrets aqui
├── main.py           ← Entry point da API
├── lambda_handler.py ← Para deploy AWS
├── requirements.txt  ← Dependências Python
├── api/              ← Endpoints
├── core/             ← Lógica central (auth, rag, db)
└── services/         ← OpenAI, documentos

frontend/
├── index.html
└── js/app.js         ← Lógica do chat

admin-panel/
├── index.html
└── js/admin.js       ← Upload e gestão

.github/
├── workflows/        ← CI/CD
│   ├── deploy.yml    ← Deploy automático
│   └── ci.yml        ← Tests e lint
└── SECRETS.md        ← Lista de secrets para configurar
```

---

## 🚀 Deploy Rápido

### Vercel (Frontend)
```bash
vercel login
vercel --prod
```

### AWS Lambda (Backend)
```bash
cd backend
pip install -r requirements.txt -t package/
cd package && zip -r ../function.zip .
cd .. && zip -g function.zip *.py
aws lambda update-function-code \
  --function-name tr4ction-backend \
  --zip-file fileb://function.zip
```

---

## 📊 Monitoramento

### Logs Backend
```bash
# Desenvolvimento
# Logs aparecem no terminal do uvicorn

# Produção (AWS)
aws logs tail /aws/lambda/tr4ction-agent-backend --follow
```

### Logs Frontend
- Abra DevTools (F12) → Console
- Ou acesse Vercel Dashboard → Seu projeto → Logs

---

## 🔄 Atualizar após mudanças

```bash
# 1. Commitar mudanças
git add .
git commit -m "feat: sua mensagem"
git push origin main

# 2. Deploy automático via GitHub Actions
# Ou manualmente:
vercel --prod  # Frontend
# Lambda via AWS CLI ou console
```

---

## 📞 Links Úteis

- **Repo GitHub:** https://github.com/lucasptrolesi-ai/Agente-Tr4ction
- **Docs Completas:** Ver pasta `docs/`
- **API Docs:** http://127.0.0.1:8000/docs (desenvolvimento)
- **OpenAI API:** https://platform.openai.com/docs

---

## ✅ Checklist Pré-Deploy

- [ ] `.env` configurado com todas as variáveis
- [ ] Secrets configurados no GitHub
- [ ] Backend testado localmente
- [ ] Frontend conecta ao backend
- [ ] Upload de arquivos funciona
- [ ] RAG retorna resultados
- [ ] Autenticação JWT funciona
- [ ] Documentação atualizada

---

**💡 Dica:** Mantenha este arquivo aberto enquanto desenvolve!
