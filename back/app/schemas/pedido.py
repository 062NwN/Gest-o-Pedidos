from pydantic import BaseModel, Field
from app.models.pedido import statusPedido
from datetime import date, datetime
from decimal import Decimal
from app.schemas.item_pedido import ItemPedidoCreate, ItemPedidoResponse, ItemPedidoUpdate
from uuid import UUID

class PedidoCreate(BaseModel):
    numero_pedido: str
    numero_os: str
    descricao: str
    itens: list[ItemPedidoCreate] = Field(min_length=1)
    fornecedor: str
    solicitante: str
    ativo: str
    local_ativo: str
    data_solicitacao: date
    previsao_entrega: date | None = None
    status: statusPedido = statusPedido.SOLICITADO

class PedidoUpdate(BaseModel):
    numero_pedido: str | None = None
    numero_os: str | None = None
    descricao: str | None = None
    itens: list[ItemPedidoUpdate] | None = None
    fornecedor: str | None = None
    solicitante: str | None = None
    ativo: str | None = None
    local_ativo: str | None = None
    data_solicitacao: date | None = None
    previsao_entrega: date | None = None
    status: statusPedido | None = None

class PedidoResponse(BaseModel):
    id: int
    numero_pedido: str
    numero_os: str
    descricao: str
    itens: list[ItemPedidoResponse]
    fornecedor: str
    solicitante: str
    ativo: str
    local_ativo: str
    data_solicitacao: date
    previsao_entrega: date | None = None
    status: statusPedido = statusPedido.SOLICITADO
    criado_em: datetime
    atualizado_em: datetime
    valor_total: Decimal | None = None
    id_usuario: UUID