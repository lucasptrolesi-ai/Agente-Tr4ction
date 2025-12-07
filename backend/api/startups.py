from typing import List
from fastapi import APIRouter
from pydantic import BaseModel, Field

router = APIRouter(prefix="/startups", tags=["startups"])


class Startup(BaseModel):
    id: int = Field(..., description="ID interno")
    name: str
    segment: str | None = None
    stage: str | None = None


# Por enquanto, lista mockada
MOCK_STARTUPS: List[Startup] = [
    Startup(id=1, name="Startup Exemplo A", segment="SaaS B2B", stage="MVP"),
    Startup(id=2, name="Startup Exemplo B", segment="Marketplace", stage="Tração"),
]


@router.get("/", response_model=List[Startup])
async def list_startups():
    return MOCK_STARTUPS
