# TR4CTION Agent V2 - Deployment Guide

## 🚀 Deploy Backend (AWS Lambda + API Gateway)

### Opção 1: AWS Lambda com Mangum

1. Instalar Mangum para adaptar FastAPI para Lambda:
```bash
pip install mangum
```

2. Criar `lambda_handler.py`:
```python
from mangum import Mangum
from main import app

handler = Mangum(app)
```

3. Deploy usando AWS SAM ou Serverless Framework:
```yaml
# serverless.yml
service: tr4ction-agent-backend

provider:
  name: aws
  runtime: python3.11
  region: us-east-1
  environment:
    OPENAI_API_KEY: ${env:OPENAI_API_KEY}
    JWT_SECRET: ${env:JWT_SECRET}
    ADMIN_USERNAME: ${env:ADMIN_USERNAME}
    ADMIN_PASSWORD: ${env:ADMIN_PASSWORD}
    ALLOWED_ORIGINS: https://seu-frontend.vercel.app
    DATABASE_URL: ${env:DATABASE_URL}

functions:
  api:
    handler: lambda_handler.handler
    events:
      - httpApi: '*'
```

### Opção 2: AWS EC2 com Docker

1. Criar `Dockerfile`:
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/ .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

2. Deploy:
```bash
docker build -t tr4ction-backend .
docker run -p 8000:8000 --env-file .env tr4ction-backend
```

### Configuração de Secrets (AWS)

Use **AWS Secrets Manager** ou **Parameter Store**:
```bash
aws secretsmanager create-secret \
  --name tr4ction/prod/openai-key \
  --secret-string "sk-proj-..."

aws secretsmanager create-secret \
  --name tr4ction/prod/admin-password \
  --secret-string "senha-super-segura"
```

---

## 🌐 Deploy Frontend (Vercel)

### 1. Preparar frontend para produção

Criar `vercel.json` na raiz do projeto:
```json
{
  "rewrites": [
    { "source": "/(.*)", "destination": "/frontend/$1" }
  ],
  "headers": [
    {
      "source": "/(.*)",
      "headers": [
        { "key": "X-Frame-Options", "value": "DENY" },
        { "key": "X-Content-Type-Options", "value": "nosniff" }
      ]
    }
  ]
}
```

### 2. Configurar variáveis de ambiente no Vercel

No dashboard da Vercel:
- `BACKEND_URL` = URL da API no AWS (ex: https://api.tr4ction.com)

### 3. Atualizar frontend/js/app.js:
```javascript
const BACKEND_URL = process.env.BACKEND_URL || "http://127.0.0.1:8000";
```

### 4. Deploy:
```bash
vercel --prod
```

---

## 🗄️ Banco de Dados

### AWS RDS PostgreSQL

1. Criar instância RDS PostgreSQL
2. Configurar security group para aceitar conexões do Lambda/EC2
3. Atualizar `DATABASE_URL`:
```bash
DATABASE_URL=postgresql+psycopg2://user:pass@endpoint.rds.amazonaws.com:5432/tr4ction
```

### Migrations (futuro)

Usar Alembic:
```bash
pip install alembic
alembic init migrations
alembic revision --autogenerate -m "Initial"
alembic upgrade head
```

---

## 📦 Armazenamento de Materiais

### AWS S3

Atualizar `services/documents.py` para usar S3:
```python
import boto3

s3 = boto3.client('s3')
BUCKET_NAME = os.getenv("S3_BUCKET", "tr4ction-materials")

async def save_uploaded_files(files: List[UploadFile]) -> int:
    for file in files:
        content = await file.read()
        s3.put_object(
            Bucket=BUCKET_NAME,
            Key=f"materials/{file.filename}",
            Body=content
        )
```

---

## 🔐 Checklist de Segurança

- [ ] Todas as secrets em AWS Secrets Manager
- [ ] CORS configurado apenas para domínios específicos
- [ ] HTTPS habilitado (AWS Certificate Manager)
- [ ] Rate limiting configurado (AWS WAF ou CloudFlare)
- [ ] Logs habilitados (CloudWatch)
- [ ] Backup do RDS configurado
- [ ] JWT com secret forte e rotacionado
- [ ] Admin password forte (mínimo 20 caracteres)

---

## 📊 Monitoramento

- **Backend**: CloudWatch Logs + Metrics
- **Frontend**: Vercel Analytics
- **Erros**: Sentry ou Rollbar
- **APM**: AWS X-Ray

---

## 🔄 CI/CD com GitHub Actions

Criar `.github/workflows/deploy.yml`:
```yaml
name: Deploy

on:
  push:
    branches: [main]

jobs:
  deploy-backend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Configure AWS
        uses: aws-actions/configure-aws-credentials@v2
        with:
          aws-access-key-id: ${{ secrets.AWS_ACCESS_KEY_ID }}
          aws-secret-access-key: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
          aws-region: us-east-1
      - name: Deploy Lambda
        run: |
          cd backend
          pip install -r requirements.txt -t package/
          cd package && zip -r ../function.zip .
          cd .. && zip -g function.zip *.py
          aws lambda update-function-code \
            --function-name tr4ction-backend \
            --zip-file fileb://function.zip

  deploy-frontend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: amondnet/vercel-action@v20
        with:
          vercel-token: ${{ secrets.VERCEL_TOKEN }}
          vercel-org-id: ${{ secrets.VERCEL_ORG_ID }}
          vercel-project-id: ${{ secrets.VERCEL_PROJECT_ID }}
          vercel-args: '--prod'
```
