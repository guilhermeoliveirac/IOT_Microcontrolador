from fastapi import APIRouter, HTTPException, Query
from app.schemas import Material
from app.utils import carregar_materiais, buscar_material_por_id
from typing import List

router = APIRouter()

# caminho do CSV (ajuste conforme seu ambiente)
CSV_PATH = "app\data\materiais.csv"


@router.get("", response_model=List[Material])
def listar_materiais(q: str | None = Query(None, description="Busca por nome ou código")):
    materiais = carregar_materiais(CSV_PATH)
    if q:
        q = q.lower()
        materiais = [
            m for m in materiais
            if q in str(m.get("nome", "")).lower() or q in str(m.get("codigo", "")).lower()
        ]
    return materiais

@router.get("/{material_id}", response_model=Material)
def obter_material(material_id: int):
    materiais = carregar_materiais(CSV_PATH)
    material = buscar_material_por_id(materiais, material_id)
    if not material:
        raise HTTPException(status_code=404, detail="Material não encontrado")
    return material