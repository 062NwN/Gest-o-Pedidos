from fastapi import APIRouter, HTTPException
from app.schemas.usuario import CreateUsuario
from app.config.database import supabase, supabase_admin

router = APIRouter(
    prefix='/api/register',
    tags=['Register']
)

@router.post('/', status_code=201)
def cadastrar_usuario(user: CreateUsuario):
    try:
        if len(user.senha) < 8:
                raise HTTPException(
                    status_code=400,
                    detail='Digite uma senha com 8 caracteres ou mais!'
                )
        
        if user.senha != user.confirmar_senha:
            raise HTTPException(
                status_code=400,
                detail='As senhas digitadas não coincidem!'
            )

        email_existe = supabase.table('usuarios').select('email').eq(
             'email', user.email
        ).execute() 

        if email_existe.data:
            raise HTTPException(
               status_code=409,
               detail='Email ja cadastrado!'
            )

        auth = supabase.auth.sign_up({
            "email": user.email,
            "password": user.senha,
            "options": {"data": {"nome": user.nome}}
        })

        if not auth.user:
            raise HTTPException(
                status_code=400, detail="Não foi possível criar o usuário na autenticação."
            )

        try:
            usuario = user.model_dump(exclude={'confirmar_senha', 'senha'}, mode='json')
            usuario['id'] = str(auth.user.id)

            # Salva na sua tabela do Supabase
            response = supabase_admin.table('usuarios').insert(usuario).execute()

            if not response.data:
                raise HTTPException(
                    status_code=500,
                    detail='Usuário criado no Auth, mas não foi registrado na tabela usuarios.'
                )

        except HTTPException:
            # Exclui o auth do supabase
            supabase_admin.auth.admin.delete_user(auth.user.id)
            raise  

        except Exception as erro_tabela:
            supabase_admin.auth.admin.delete_user(auth.user.id)
            raise HTTPException(
                status_code=500,
                detail=(
                    f"Erro ao salvar dados na tabela. Cadastro desfeito: {erro_tabela}"
                )
            )

        return {
            "mensagem": f"Usuário registrado com sucesso!"
        }

    except HTTPException:
         raise
    
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail='Não foi possivel se conectar! Erro: ' + str(error)
        )