# Contribuindo para TR4CTION Agent V2

## 🔧 Setup de Desenvolvimento

1. Clone o repositório:
```bash
git clone https://github.com/lucasptrolesi-ai/Agente-Tr4ction.git
cd Agente-Tr4ction
```

2. Configure o backend:
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows

pip install -r requirements.txt
cp .env.example .env
# Edite .env com suas credenciais
```

3. Rode o backend:
```bash
uvicorn main:app --reload
```

4. Em outro terminal, rode o frontend:
```bash
cd frontend
python -m http.server 5500
```

5. Admin panel:
```bash
cd admin-panel
python -m http.server 5501
```

## 📝 Padrões de Código

### Backend (Python)
- Use **type hints** em todas as funções
- Docstrings no formato Google
- Black para formatação (line-length 100)
- Isort para imports
- Pytest para testes

Exemplo:
```python
from typing import List, Optional
from pydantic import BaseModel

async def process_data(
    items: List[str],
    filter_by: Optional[str] = None
) -> dict:
    """
    Processa lista de items aplicando filtro opcional.
    
    Args:
        items: Lista de strings para processar
        filter_by: Filtro opcional a aplicar
        
    Returns:
        Dicionário com resultados processados
    """
    # implementação
    pass
```

### Frontend (JavaScript)
- Use `const` por padrão, `let` quando necessário
- Camelcase para variáveis e funções
- Comentários apenas quando lógica não é óbvia
- Async/await para chamadas HTTP

## 🌳 Git Workflow

1. Crie uma branch para sua feature:
```bash
git checkout -b feature/nome-da-feature
```

2. Commits semânticos:
```
feat: adiciona busca semântica no RAG
fix: corrige validação de JWT expirado
docs: atualiza guia de deploy AWS
refactor: reorganiza estrutura de pastas
test: adiciona testes para upload de arquivos
```

3. Push e PR:
```bash
git push origin feature/nome-da-feature
```

## 🧪 Testes

### Rodando testes:
```bash
cd backend
pytest tests/ -v
```

### Estrutura de testes:
```
backend/tests/
├── test_agent.py
├── test_auth.py
├── test_rag.py
└── test_documents.py
```

Exemplo de teste:
```python
import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
```

## 📦 Adicionando Dependências

1. Adicione ao `requirements.txt`
2. Documente o uso no PR
3. Verifique compatibilidade com AWS Lambda

## 🔒 Segurança

- **NUNCA** commite `.env` ou secrets
- Use variáveis de ambiente para configuração
- Valide todos os inputs de usuário
- Sanitize dados antes de salvar

## 📚 Documentação

- Atualize README.md se mudar funcionalidade principal
- Documente endpoints novos em docstrings
- Atualize ARQUITETURA.md se mudar estrutura

## ✅ Checklist do PR

Antes de abrir um PR, verifique:

- [ ] Código segue os padrões do projeto
- [ ] Testes passam localmente
- [ ] Documentação atualizada
- [ ] Sem credenciais hardcoded
- [ ] Commits com mensagens descritivas
- [ ] Branch atualizada com main
- [ ] .env.example atualizado se novos campos

## 🐛 Reportando Bugs

Use as issues do GitHub com:
- Descrição clara do problema
- Steps para reproduzir
- Comportamento esperado vs atual
- Logs/screenshots se aplicável
- Ambiente (OS, versão Python, etc.)

## 💡 Sugestões de Features

Abra uma issue com label `enhancement`:
- Problema que resolve
- Solução proposta
- Casos de uso
- Mockups/exemplos se aplicável

## 📞 Contato

Dúvidas? Entre em contato:
- GitHub Issues: [Agente-Tr4ction/issues](https://github.com/lucasptrolesi-ai/Agente-Tr4ction/issues)
- Maintainer: [@lucasptrolesi-ai](https://github.com/lucasptrolesi-ai)
