from typing import List
from fastapi import APIRouter, UploadFile, File, Depends

from services.documents import save_uploaded_files
from core.auth import verify_token

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/knowledge")
async def knowledge_status():
    # No futuro: ler de um índice real de RAG
    return {
        "docs": 0,
        "steps": [],
        "message": "RAG ainda não configurado. Use o painel para subir materiais."
    }


@router.post("/upload-materials")
async def upload_materials(
    files: List[UploadFile] = File(...),
    user: str = Depends(verify_token)
):
    """Upload de materiais - requer autenticação JWT."""
    saved = await save_uploaded_files(files)
    return {"saved": saved, "uploaded_by": user}
