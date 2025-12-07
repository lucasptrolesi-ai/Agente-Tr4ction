from typing import List, Dict, Any
from openai import AsyncOpenAI, OpenAIError
from core.config import settings

if not settings.openai_api_key:
    raise RuntimeError("OPENAI_API_KEY não configurada no .env")

client = AsyncOpenAI(api_key=settings.openai_api_key)


async def chat_completion(
    messages: List[Dict[str, Any]],
    temperature: float = 0.2,
    model: str = settings.openai_model,
    max_tokens: int = 1500,
) -> str:
    """Wrapper da Responses API OpenAI."""

    try:
        response = await client.responses.create(
            model=model,
            input=messages,
            temperature=temperature,
            max_output_tokens=max_tokens,
            timeout=30,
        )
    except OpenAIError as e:
        raise RuntimeError(f"Falha na chamada OpenAI: {e}")
    except Exception as e:
        raise RuntimeError(f"Erro inesperado ao chamar OpenAI: {e}")

    output = getattr(response, "output_text", None)
    if not output:
        try:
            output = response.output[0].content[0].text  # type: ignore
        except Exception:
            output = ""

    return output or ""
