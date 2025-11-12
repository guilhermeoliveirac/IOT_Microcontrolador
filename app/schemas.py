from pydantic import BaseModel, Field
from typing import Optional

class Material(BaseModel):
    id: int
    nome: str = Field(..., min_length=1)
    codigo: Optional[str] = None
    quantidade: int
    secretaria: Optional[str] = None