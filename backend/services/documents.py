from typing import List
from pathlib import Path
import os

from fastapi import UploadFile, HTTPException

# Local onde os materiais serão salvos
MATERIALS_DIR = Path(os.getenv("MATERIALS_DIR", "data/materials"))
MATERIALS_DIR.mkdir(parents=True, exist_ok=True)

# Extensões permitidas
ALLOWED_EXTENSIONS = {".pdf", ".pptx", ".ppt", ".docx", ".doc", ".txt", ".md"}
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB


async def save_uploaded_files(files: List[UploadFile]) -> int:
    """Salva arquivos com validação de tipo e tamanho."""
    saved = 0
    for file in files:
        # Validar extensão
        file_ext = Path(file.filename).suffix.lower()
        if file_ext not in ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=400,
                detail=f"Extensão {file_ext} não permitida. Use: {', '.join(ALLOWED_EXTENSIONS)}"
            )
        
        # Ler e validar tamanho
        content = await file.read()
        if len(content) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=400,
                detail=f"Arquivo {file.filename} muito grande (max {MAX_FILE_SIZE//1024//1024}MB)"
            )
        
        # Salvar com nome único se já existir
        dest = MATERIALS_DIR / file.filename
        counter = 1
        while dest.exists():
            stem = Path(file.filename).stem
            dest = MATERIALS_DIR / f"{stem}_{counter}{file_ext}"
            counter += 1
        
        with dest.open("wb") as f:
            f.write(content)
        saved += 1
    
    return saved
