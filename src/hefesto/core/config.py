# Validação de variáveis de ambiente (Pydantic Settings)

from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8', extra='ignore')
    
    gemini_api_key: SecretStr
    gemini_model: str = 'gemini-3.5-flash-lite'
