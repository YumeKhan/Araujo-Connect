from fastapi import HTTPException, Security
from fastapi.security.api_key import APIKeyHeader

# Nome do cabeçalho de segurança
API_KEY_NAME = "X-Araujo-Auth"
api_key_header = APIKeyHeader(name=API_KEY_NAME, auto_error=False)

# Sua chave mestra (Mantenha em segredo!)
AUTHORIZED_KEYS = ["ARJ-PROD-7d8a9b2c-e1f4-4d32-b9a1-f2c3d4e5f6g7"]

async def validate_api_key(api_key: str = Security(api_key_header)):
    if api_key in AUTHORIZED_KEYS:
        return api_key
    raise HTTPException(
        status_code=403, 
        detail="Acesso Negado: Você não tem permissão para alterar o informativo."
    )