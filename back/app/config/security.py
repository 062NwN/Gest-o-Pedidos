import bcrypt
from uuid import UUID
from dataclasses import dataclass
from uuid import UUID
from app.config.database import get_supabase_autenticado, supabase
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from supabase import Client

def gerar_hash(senha: str):
    senha_bytes = senha.encode('utf-8')
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(senha_bytes, salt)

def verficar_senha(senha_digitada: str, hash_salvo: bytes) -> bool:
    senha_bytes = senha_digitada.encode('utf-8')
    return bcrypt.checkpw(senha_bytes, hash_salvo)

# HTTPBearer cria automaticamente o botão "Authorize" no Swagger UI
security = HTTPBearer()

@dataclass
class UsuarioAutenticado:
  id: UUID
  db: Client  # Cliente Supabase já com o token do usuário injetado

def get_usuario_atual(
    credenciais: HTTPAuthorizationCredentials = Depends(security),
) -> UsuarioAutenticado:
  token = credenciais.credentials
  try:
    resposta = supabase.auth.get_user(token)

    if not resposta or not resposta.user:
      raise HTTPException(
          status_code=401, detail='Token inválido ou expirado.'
      )

    # Cria o cliente com o token deste usuário específico
    db_autenticado = get_supabase_autenticado(token)

    return UsuarioAutenticado(
        id=UUID(str(resposta.user.id)), db=db_autenticado
    )

  except HTTPException:
    raise
  except Exception:
    raise HTTPException(
        status_code=401, detail='Não foi possível validar as credenciais.'
    )