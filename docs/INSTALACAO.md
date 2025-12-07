# Instalação – TR4CTION Agent V2

## 1. Clonar o projeto

```bash
git clone <seu-repo>.git
cd Tr4ction_Agent_V2
```

## 2. Criar ambiente virtual

```bash
python -m venv venv
venv\Scripts\activate  # Windows
# ou
source venv/bin/activate  # Linux/Mac
```

## 3. Backend

```bash
cd backend
pip install -r requirements.txt
cp .env.example .env  # e edite com sua OPENAI_API_KEY
uvicorn main:app --reload
```

O backend sobe em: `http://127.0.0.1:8000`.

## 4. Frontend estático

Em outro terminal:

```bash
cd frontend
python -m http.server 5500
```

Acesse em: `http://localhost:5500/index.html`.

## 5. Admin Panel

Por enquanto é um HTML estático que também consome a API:

```bash
cd admin-panel
python -m http.server 5501
```

Acesse em: `http://localhost:5501/index.html`.
