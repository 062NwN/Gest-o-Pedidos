from fastapi import APIRouter, HTTPException, Depends
from app.config.database import supabase
from app.schemas.pedido import PedidoCreate
from uuid import UUID
from app.config.security import get_usuario_atual

# Cria o roteador com prefixo e tags
router = APIRouter(
    prefix='/api/pedidos',
    tags=['Pedidos']
)

@router.post('/', status_code=201)
def criar_pedido(pedido: PedidoCreate, usuario: UUID = Depends(get_usuario_atual)):
    try:
        # PROCURA SE O NUMERO DO PEDIDO FOI CRIADO ANTES
        dados = supabase.table('pedidos').select('numero_pedido').eq(
            'numero_pedido', pedido.numero_pedido
        ).execute()

        valor_total = 0

        for item in pedido.itens:
            if item.valor_unitario is not None:
                valor_total += item.quantidade * item.valor_unitario

        if dados.data:
            raise HTTPException(
                status_code=409,
                detail='O número do pedido ja foi cadastrado anteriormente!'
            )

        # CRIA UM DICIONARIO DO PEDIDO PARA MANDA PARA O SUPABASE
        dicionario_pedido = pedido.model_dump(exclude={'itens'}, mode='json')

        # SUBSTITUI O VALOR TOTAL DO BANCO
        dicionario_pedido['valor_total'] = str(valor_total)
        dicionario_pedido['id_usuario'] = str(usuario.id) 

        # MANDA PRO BANCO DE DADOS
        resposta = supabase.table('pedidos').insert(dicionario_pedido).execute()

        itens = []
        id_pedido = resposta.data[0]['id']

        # PERCORRE CADA ITEM DO PEDIDO E ADICIONA O ID DO PEDIDO
        for item in pedido.itens:
            dados_itens = item.model_dump(mode='json')
            dados_itens['pedido_id'] = id_pedido
            itens.append(dados_itens)

        # MANDA O ITEM DO PEDIDO PARA O BANCO DE DADOS
        resposta_itens = supabase.table('itens_pedido').insert(itens).execute()

        return {
            "mensagem": "Pedido e itens criados com sucesso",
            "pedido": resposta.data,
            "itens": resposta_itens.data
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=503,
            detail=f'Não foi possivel se comunicar com banco de dados! Error: {error}'
        )

@router.get('/', status_code=200)
def listar_pedidos():
    return supabase.table('pedidos').select('*, itens_pedido(*)').execute()


@router.get('/{id_pedido}', status_code=200)
def buscar_pedido(id_pedido: int):
    try:
        resposta = (supabase.table('pedidos').select('*, itens_pedido(*)').eq('id', id_pedido).single().execute()).data
        return resposta
    except Exception as error:
        raise HTTPException(
            status_code=404,
            detail=f'Pedido não encontrado! Erro: {error}'
        )