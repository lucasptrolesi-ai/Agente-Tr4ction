from typing import List, Optional
from dataclasses import dataclass
from pathlib import Path
import os


@dataclass
class RetrievedDoc:
    step: str
    title: str
    text: str


class RagEngine:
    """
    Motor RAG para busca semântica nos materiais da trilha TR4CTION.
    
    Versão inicial: busca por palavras-chave nos arquivos .txt/.md
    TODO: Implementar embeddings com sentence-transformers + vector store
    """

    def __init__(self):
        self.materials_dir = Path(os.getenv("MATERIALS_DIR", "data/materials"))
        self.materials_dir.mkdir(parents=True, exist_ok=True)
        self._docs_cache: List[RetrievedDoc] = []
        self._load_materials()

    def _load_materials(self):
        """Carrega materiais em memória (busca simples por texto)."""
        self._docs_cache = []
        
        if not self.materials_dir.exists():
            return
        
        for file_path in self.materials_dir.glob("**/*"):
            if not file_path.is_file():
                continue
            
            # Por enquanto apenas .txt e .md
            if file_path.suffix.lower() not in [".txt", ".md"]:
                continue
            
            try:
                content = file_path.read_text(encoding="utf-8", errors="ignore")
                # Inferir etapa pelo nome do arquivo
                step = self._infer_step_from_filename(file_path.name)
                
                self._docs_cache.append(
                    RetrievedDoc(
                        step=step,
                        title=file_path.stem,
                        text=content
                    )
                )
            except Exception as e:
                print(f"Erro ao carregar {file_path}: {e}")

    def _infer_step_from_filename(self, filename: str) -> str:
        """Infere etapa da trilha pelo nome do arquivo."""
        filename_lower = filename.lower()
        
        steps_keywords = {
            "diagnostico": ["diagnostico", "diagnostic"],
            "icp": ["icp", "perfil", "cliente"],
            "persona": ["persona", "buyer"],
            "swot": ["swot", "analise"],
            "posicionamento": ["posicionamento", "position", "puv"],
            "funil": ["funil", "funnel"],
            "conteudo": ["conteudo", "content"],
            "midia": ["midia", "ads", "trafego"],
            "metricas": ["metricas", "metrics", "kpi"]
        }
        
        for step, keywords in steps_keywords.items():
            if any(kw in filename_lower for kw in keywords):
                return step
        
        return "geral"

    def search(
        self,
        query: str,
        top_k: int = 5,
        step_filter: Optional[str] = None,
    ) -> List[RetrievedDoc]:
        """
        Busca documentos relevantes.
        
        Versão inicial: busca por palavras-chave
        TODO: Implementar busca semântica com embeddings
        """
        if not self._docs_cache:
            return []
        
        query_lower = query.lower()
        results = []
        
        for doc in self._docs_cache:
            # Filtrar por etapa se especificado
            if step_filter and step_filter != "todas" and doc.step != step_filter:
                continue
            
            # Score simples: conta quantas palavras da query aparecem no texto
            score = sum(1 for word in query_lower.split() if word in doc.text.lower())
            
            if score > 0:
                results.append((score, doc))
        
        # Ordenar por score e retornar top_k
        results.sort(key=lambda x: x[0], reverse=True)
        return [doc for _, doc in results[:top_k]]

    def reload(self):
        """Recarrega materiais do disco."""
        self._load_materials()


rag_engine = RagEngine()
