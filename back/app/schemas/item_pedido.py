from pydantic import BaseModel
from app.models.item_pedido import UnidadeMedida
from decimal import Decimal 
from datetime import datetime

class ItemPedidoCreate(BaseModel):
    descricao: str
    quantidade: Decimal
    unidade_medida: UnidadeMedida = UnidadeMedida.UN
    valor_unitario: Decimal | None = None

class ItemPedidoUpdate(BaseModel):
    descricao: str | None = None
    quantidade: Decimal | None = None
    unidade_medida: UnidadeMedida | None = None
    valor_unitario: Decimal | None = None

class ItemPedidoResponse(BaseModel):
    id: int
    pedido_id: int
    descricao: str
    quantidade: Decimal
    unidade_medida: UnidadeMedida = UnidadeMedida.UN
    valor_unitario: Decimal | None = None
    criado_em: datetime