from typing import List, Literal
from pydantic import BaseModel, Field
from fastapi import APIRouter, HTTPException

from core.rag_engine import rag_engine
from services.openai_client import chat_completion

router = APIRouter(prefix="/agent", tags=["agent"])


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str


class AgentRequest(BaseModel):
    startup_id: str = Field(..., description="Identificador da startup / nome")
    step: str = Field(
        "todas",
        description="Bloco da trilha (diagnostico, icp, swot, persona, funil, etc.)",
    )
    history: List[ChatMessage] = Field(default_factory=list)
    user_input: str = Field(..., description="Pergunta do founder")


class AgentResponse(BaseModel):
    response: str


@router.post("/ask", response_model=AgentResponse)
async def ask_agent(payload: AgentRequest) -> AgentResponse:
    """Chat principal usado pelo founder."""

    try:
        docs = rag_engine.search(
            payload.user_input,
            top_k=5,
            step_filter=payload.step,
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao consultar materiais oficiais: {e}",
        )

    if docs:
        ctx_blocks = []
        for i, d in enumerate(docs, start=1):
            snippet = (d.text or "")[:900]
            ctx_blocks.append(f"[DOC {i}] ({d.step}) {d.title}\n{snippet}")
        context_text = "\n\n".join(ctx_blocks)
        if len(context_text) > 6000:
            context_text = context_text[:6000]
    else:
        context_text = (
            "Ainda não há materiais carregados para esta trilha. "
            "Responda de forma genérica, mas sempre reforçando a importância "
            "dos conceitos de marketing da trilha TR4CTION: diagnóstico, ICP, "
            "persona, posicionamento, funil, conteúdo, mídia paga e métricas."
        )

    system_msg = {
        "role": "system",
        "content": (
            "Você é o TR4CTION Agent Marketing, mentor oficial da trilha de marketing "
            "da FCJ Venture Builder. Você auxilia founders de startups de todo o Brasil.\n\n"
            "Regras de comunicação:\n"
            "- Fale sempre em português do Brasil.\n"
            "- Seja direto, prático e amigável, como numa mentoria 1:1.\n"
            "- Não use markdown avançado (sem ###, ##, **negrito** ou listas com '-').\n"
            "- Use parágrafos curtos.\n"
            "- Quando precisar listar algo, use 1. 2. 3.\n"
            "- Sempre conecte a resposta à realidade de uma startup (aquisição, retenção, CAC, LTV, funil etc.).\n"
            "- No final da resposta, termine com o bloco: Proximos passos práticos: "
            "seguido de 2 ou 3 ações concretas que o founder pode fazer hoje.\n\n"
            "Use principalmente o contexto dos materiais oficiais fornecido pelo sistema. "
            "Se a informação não estiver clara nos materiais, explique isso e proponha "
            "como o founder pode validar na prática."
        ),
    }

    history_msgs = [m.dict() for m in payload.history]

    user_msg = {
        "role": "user",
        "content": (
            f"Startup: {payload.startup_id}\n"
            f"Bloco da trilha: {payload.step}\n\n"
            f"Pergunta do founder: {payload.user_input}\n\n"
            "Contexto de materiais oficiais TR4CTION (não mostre isso literalmente):\n"
            f"{context_text}\n\n"
            "Agora responda seguindo as regras do sistema e o formato pedido."
        ),
    }

    messages = [system_msg, *history_msgs, user_msg]

    try:
        answer = await chat_completion(messages)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao chamar o modelo de IA: {e}",
        )

    if not answer or not answer.strip():
        answer = (
            "Tive um problema para gerar a resposta agora. "
            "Tente reformular a pergunta em uma frase mais direta."
        )

    return AgentResponse(response=answer)
