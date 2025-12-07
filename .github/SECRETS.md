# Configuração de Secrets - GitHub Actions

Para o deploy automático funcionar, você precisa configurar os seguintes secrets no GitHub:

## 📍 Como adicionar secrets no GitHub

1. Acesse: `https://github.com/lucasptrolesi-ai/Agente-Tr4ction/settings/secrets/actions`
2. Clique em "New repository secret"
3. Adicione cada secret abaixo

---

## 🔐 Secrets Obrigatórios

### AWS Credentials
```
AWS_ACCESS_KEY_ID=AKIA...
AWS_SECRET_ACCESS_KEY=wJalr...
```
**Como obter:** IAM Console → Users → Security credentials → Create access key

---

### OpenAI
```
OPENAI_API_KEY=sk-proj-...
OPENAI_MODEL=gpt-5.1-mini
```
**Como obter:** https://platform.openai.com/api-keys

---

### Admin Credentials
```
ADMIN_USERNAME=fcj_admin
ADMIN_PASSWORD=senha-super-segura-com-minimo-20-caracteres
```
**Dica:** Use um gerador de senhas: `openssl rand -base64 32`

---

### JWT
```
JWT_SECRET=sua-chave-secreta-jwt-longa-e-aleatoria
```
**Gerar:** `openssl rand -hex 32`

---

### CORS
```
ALLOWED_ORIGINS=https://seu-frontend.vercel.app,https://admin.seu-dominio.com
```
**Atualizar após deploy:** Adicione as URLs reais do Vercel

---

### Database
```
DATABASE_URL=postgresql+psycopg2://user:pass@endpoint.rds.amazonaws.com:5432/tr4ction
```
**Como obter:** AWS RDS → Databases → Seu banco → Connectivity & security

---

### Vercel
```
VERCEL_TOKEN=...
VERCEL_ORG_ID=team_...
VERCEL_PROJECT_ID=prj_...
```

**Como obter:**
1. Token: https://vercel.com/account/tokens → Create Token
2. Org ID e Project ID: Execute `vercel project ls` após login

---

## ✅ Verificar configuração

Após adicionar todos os secrets, vá em:
- **Actions** → **Deploy to Production** → **Run workflow**

Se tudo estiver correto, o deploy será realizado automaticamente.

---

## 🔒 Segurança

- ⚠️ **NUNCA** commite secrets no código
- ✅ Use AWS Secrets Manager em produção para maior segurança
- 🔄 Rode secrets periodicamente (a cada 90 dias)
- 📊 Monitore acessos no CloudTrail

---

## 🆘 Troubleshooting

### Erro: "AWS credentials not found"
→ Verifique se `AWS_ACCESS_KEY_ID` e `AWS_SECRET_ACCESS_KEY` estão configurados

### Erro: "Lambda function not found"
→ Crie a função Lambda primeiro:
```bash
aws lambda create-function \
  --function-name tr4ction-agent-backend \
  --runtime python3.11 \
  --role arn:aws:iam::YOUR_ACCOUNT:role/lambda-execution-role \
  --handler lambda_handler.handler \
  --zip-file fileb://function.zip
```

### Erro: "Vercel deployment failed"
→ Verifique se o projeto existe no Vercel e os IDs estão corretos
