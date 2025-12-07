# backend/api/templates.py

from typing import Dict, Any, List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from fastapi.responses import Response

from core.rag_engine import rag_engine
from services.openai_client import chat_completion

router = APIRouter(prefix="/templates", tags=["templates"])


# ==============================
# MODELOS Pydantic
# ==============================

class TR4Config(BaseModel):
    startup: str = Field("", description="Nome da startup")
    founder: str = Field("", description="Nome do founder")
    step: str = Field("todas", description="Etapa da trilha selecionada no front")


class TemplateSuggestRequest(BaseModel):
    field: str = Field(..., description="Nome do campo (ex: dor principal, PUV, ICP)")
    step: str = Field("todas", description="Etapa da trilha (diagnostico, icp, persona, swot, etc.)")
    config: Optional[TR4Config] = Field(None, description="Dados de contexto enviados pelo front")


class TemplateSuggestResponse(BaseModel):
    suggestion: str


class TemplateExportRequest(BaseModel):
    startup: str
    step: str
    template_name: str
    fields: Dict[str, str]  # exemplo: {"dor_principal": "...", "ICP": "...", ...}


# ==============================
# ENDPOINT: SUGESTÃO DE CAMPO
# ==============================

@router.post("/suggest", response_model=TemplateSuggestResponse)
async def suggest_field(payload: TemplateSuggestRequest) -> TemplateSuggestResponse:
    """
    Gera uma sugestão de preenchimento para um campo específico do template
    (ex: 'dor principal', 'PUV', 'ICP') usando o estilo oficial do TR4CTION Agent.
    """

    startup_name = payload.config.startup if payload.config else "Startup"
    founder_name = payload.config.founder if payload.config else "Founder"
    step = payload.step or "todas"
    field_name = payload.field

    # 1) Recuperar contexto da trilha via RAG (se houver base carregada)
    query = f"Conteúdo para o campo '{field_name}' da etapa '{step}' em uma trilha de marketing."
    docs = rag_engine.search(query, top_k=4, step_filter=step)

    if docs:
        ctx_blocks: List[str] = []
        for i, d in enumerate(docs, start=1):
            ctx_blocks.append(
                f"[DOC {i}] ({d.step}) {d.title}\n{d.text[:800]}"
            )
        context_text = "\n\n".join(ctx_blocks)
    else:
        context_text = (
            "Ainda não há materiais oficiais carregados para esta etapa. "
            "Use apenas conceitos gerais de marketing, ICP, persona, proposta de valor, funil e conteúdo."
        )

    # 2) Mensagem de sistema no estilo oficial do TR4CTION Agent
    system_msg = {
        "role": "system",
        "content": (
            "Você é o TR4CTION Agent, mentor oficial da trilha TR4CTION da FCJ Venture Builder. "
            "Seu papel é ajudar founders a preencherem os templates da trilha de marketing.\n\n"
            "Estilo da resposta:\n"
            "- Texto organizado, direto e em linguagem simples.\n"
            "- Use bullet points quando fizer sentido.\n"
            "- Evite parágrafos gigantes.\n"
            "- No máximo 3 blocos principais.\n"
            "- Escreva sempre em português do Brasil.\n"
        ),
    }

    # 3) Mensagem de usuário com contexto
    user_msg = {
        "role": "user",
        "content": (
            f"Startup: {startup_name}\n"
            f"Founder: {founder_name}\n"
            f"Etapa da trilha: {step}\n"
            f"Campo do template: {field_name}\n\n"
            "Contexto de materiais oficiais TR4CTION (se houver):\n"
            f"{context_text}\n\n"
            "Tarefa:\n"
            f"Gere uma sugestão de preenchimento para o campo '{field_name}'. "
            "A sugestão deve ser prática, clara e pronta para ser colada no template, "
            "sem explicações sobre o que é SWOT/ICP/etc., apenas o conteúdo sugerido em si."
        ),
    }

    try:
        suggestion_text = await chat_completion(
            messages=[system_msg, user_msg],
            temperature=0.35,
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao chamar o modelo de IA: {e}",
        )

    return TemplateSuggestResponse(suggestion=suggestion_text.strip())


# ==============================
# ENDPOINT: EXPORTAR TEMPLATE (CSV)
# ==============================

@router.post("/export", response_class=Response)
async def export_template_csv(payload: TemplateExportRequest) -> Response:
    """
    Recebe os dados de um template preenchido e devolve um CSV.
    Esse CSV pode ser baixado pelo founder e enviado para a FCJ,
    ou importado em outros sistemas.
    """

    # Monta cabeçalho e linha única
    headers = ["startup", "step", "template_name", *payload.fields.keys()]
    values = [payload.startup, payload.step, payload.template_name, *payload.fields.values()]

    # CSV simples em memória
    csv_line = ";".join(headers) + "\n" + ";".join(value.replace(";", ",") for value in values)

    return Response(
        content=csv_line,
        media_type="text/csv; charset=utf-8",
        headers={
            "Content-Disposition": f'attachment; filename="{payload.template_name}_template.csv"'
        },
    )
