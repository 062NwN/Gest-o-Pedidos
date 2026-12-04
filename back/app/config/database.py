import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

key = os.getenv('SUPABASE_KEY')
url = os.getenv('SUPABASE_URL')
secret_key = os.getenv('SUPABASE_SECRET_KEY')

if not key:
    raise ValueError('Chave key da supabase não encontrada!')

if not url:
    raise ValueError('URL da subapase não encontrada!')

if not secret_key:
    raise ValueError('Chave key secreta da subapase não encontrada!')

supabase = create_client(url, key)
supabase_admin = create_client(url, secret_key)

# Cria um cliente isolado autenticado com o token do usuário
def get_supabase_autenticado(token: str) -> Client:
  client = create_client(url, key)
  client.postgrest.auth(token)
  return client