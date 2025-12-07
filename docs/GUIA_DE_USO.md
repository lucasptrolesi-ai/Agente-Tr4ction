# Guia de Uso – TR4CTION Agent V2

## Perfis

- **Founder** – usa o `frontend/` para conversar com o agente e preencher trilha.
- **Time FCJ** – usa o `admin-panel/` para subir materiais oficiais da trilha.

## Fluxo básico

1. Time FCJ acessa o painel admin e faz upload de materiais (PPTX, PDFs etc.).
2. O backend processa e indexa os materiais (módulo `services/documents.py` + `core/rag_engine.py`).
3. Founders acessam o frontend, configuram sua startup e conversam com o agente.
4. O agente combina:
   - Pergunta do founder
   - Etapa da trilha
   - Conteúdo oficial FCJ
   - Modelo OpenAI (gpt-5.x)
5. O agente responde em formato amigável, com próximos passos práticos.

## Próximos passos de evolução

- Integrar banco PostgreSQL em `core/database.py`.
- Persistir startups, founders, interações e templates preenchidos.
- Expandir painel admin com dashboards de uso e métricas.
