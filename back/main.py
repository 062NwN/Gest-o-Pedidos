import os
import uvicorn 
from fastapi import FastAPI
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware

# Importando Rotas
from app.routers import pedido, register, login

# Carregando .env
load_dotenv()

# Iniciando App
app = FastAPI()

# Iniciando cors
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Variaveis do .env
port = int(os.getenv('PORT'))
host = os.getenv('HOST')

# Iniciando Rotas
app.include_router(pedido.router)
app.include_router(register.router)
app.include_router(login.router)

@app.get('/')
def servidor():
    return {'mensagem': f'Servidor rodando localhost:{port}'}

if __name__ == '__main__':
    uvicorn.run(
        'main:app',
        port=port,
        host=host,
        reload=True
    )