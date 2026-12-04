from pydantic import BaseModel
from datetime import date, datetime
from decimal import Decimal
from enum import Enum

class statusPedido(Enum):
    SOLICITADO = 'Solicitado'
    EM_APROVACAO = 'Em aprovação'
    APROVADO = 'Aprovado'
    ENVIADO_AO_FORNECEDOR = 'Enviado ao fornecedor'
    PARCIALMENTE_RECEBIDO = 'Parcialmente recebido'
    RECEBIDO = 'Recebido'
    CANCELADO = 'Cancelado'

class Pedido(BaseModel):
    id: int
    numero_pedido: str
    numero_os: str
    descricao: str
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