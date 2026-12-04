from pydantic import BaseModel, EmailStr, Field

class CreateUsuario(BaseModel):
    nome: str
    email: EmailStr
    senha: str = Field(min_length=8)
    confirmar_senha: str = Field(min_length=8)
    ativo: bool = True

class UpdateUsuario(BaseModel):
    nome: str | None = None
    email: EmailStr | None = None
    senha: str | None = Field(default=None, min_length=8)

class ResponseUsuario(BaseModel):
    id: int
    nome: str
    email: EmailStr
    senha: str = Field(min_length=8)
    ativo: bool = True
    admin: bool = False

class LoginUser(BaseModel):
    email: EmailStr
    senha: str