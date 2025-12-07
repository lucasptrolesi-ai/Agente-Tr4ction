# Security Policy

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 1.x     | :white_check_mark: |

## Reporting a Vulnerability

**⚠️ Por favor, NÃO abra issues públicas para vulnerabilidades de segurança.**

Se você descobrir uma vulnerabilidade de segurança, por favor envie um email para:
- **lucasptrolesi.ai@fcj.com** (ou crie uma issue privada)

### O que incluir no reporte:

1. **Descrição da vulnerabilidade**
2. **Steps para reproduzir**
3. **Impacto potencial**
4. **Sugestões de correção (se tiver)**

### O que esperar:

- Confirmaremos o recebimento em **24 horas**
- Investigaremos e forneceremos feedback em **72 horas**
- Trabalharemos em uma correção e release
- Creditaremos você na correção (se desejar)

---

## Práticas de Segurança

### Para Desenvolvedores:

✅ **FAÇA:**
- Use variáveis de ambiente para secrets
- Valide todos os inputs de usuário
- Use HTTPS em produção
- Mantenha dependências atualizadas
- Revise código antes de merge

❌ **NÃO FAÇA:**
- Commite credenciais no código
- Use senhas fracas
- Desabilite CORS em produção
- Ignore avisos de segurança do `safety`

### Para Deployment:

- Use **AWS Secrets Manager** para produção
- Configure **AWS WAF** para rate limiting
- Habilite **CloudTrail** para auditoria
- Configure **RDS encryption** at rest
- Use **HTTPS** apenas (certificados via ACM)

---

## Vulnerabilidades Conhecidas

Nenhuma no momento. Cheque as [releases](https://github.com/lucasptrolesi-ai/Agente-Tr4ction/releases) para patches de segurança.

---

## Atualizações de Segurança

Patches de segurança serão lançados o mais rápido possível e comunicados via:
- GitHub Releases
- Issues marcadas com `security`
- Email para mantenedores

---

## Compliance

Este projeto segue:
- OWASP Top 10 guidelines
- LGPD (Lei Geral de Proteção de Dados)
- AWS Security Best Practices
