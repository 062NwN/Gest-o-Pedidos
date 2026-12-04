import os
from supabase import create_client
from dotenv import load_dotenv

load_dotenv()

key = os.getenv('SUPABASE_KEY')
url = os.getenv('SUPABASE_URL')

if not key:
    raise ValueError('Chave key da supabase não encontrada!')

if not url:
    raise ValueError('URL da subapase não encontrada!')


supabase = create_client(url, key)