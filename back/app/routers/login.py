from fastapi import APIRouter, HTTPException
from app.schemas.usuario import LoginUser
from app.config.database import supabase

router = APIRouter(
    prefix='/api/login',
    tags=['Login']
)

@router.post('/', status_code=201)
def login(user: LoginUser):
    try:
        auth = supabase.auth.sign_in_with_password(
        {"email": user.email, "password": user.senha}
        )

        if not auth.session:
            raise HTTPException(
                status_code=401, detail="Não foi possível iniciar a sessão."
            )

        # Retorno padrão OAuth2 (facilita a integração com o Swagger e frontends)
        return {
            "access_token": auth.session.access_token,
            "token_type": "bearer",
            "user_id": str(auth.user.id),
        }
    except HTTPException:
        raise
    except Exception:
        # Por segurança, não informe se o erro foi no e-mail ou na senha
        raise HTTPException(status_code=401, detail="E-mail ou senha inválidos.")
