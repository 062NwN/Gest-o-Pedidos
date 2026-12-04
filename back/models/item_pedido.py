from pydantic import BaseModel
from enum import Enum
from decimal import Decimal
from datetime import datetime

class UnidadeMedida(Enum):
    UN = 'UN'
    LT = 'LT'
    CX = 'CX'
    BD = 'BD'
    PCT = 'PCT'
    MT = 'MT'
    KG = 'KG'

class ItemPedido(BaseModel):
    id: int
    pedido_id: int
    descricao: str
    quantidade: Decimal
    unidade_medida: UnidadeMedida = UnidadeMedida.UN
    valor_unitario: Decimal | None = None
    criado_em: datetime
