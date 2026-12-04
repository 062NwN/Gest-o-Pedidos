from pydantic import BaseModel
from datetime import datetime

class Historico(BaseModel):
    id: int
    pedido_id: int
    tipo: str
    texto: str | None = None
    status_anterior: str | None = None
    status_novo: str | None = None
    criado_em: datetime