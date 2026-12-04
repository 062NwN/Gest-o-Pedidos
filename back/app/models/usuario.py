from pydantic import BaseModel, EmailStr, Field
from uuid import UUID

class Usuario(BaseModel):
    id: UUID
    nome: str
    email: EmailStr
    senha: str = Field(min_length=8)
    ativo: bool = True
    admin: bool = False