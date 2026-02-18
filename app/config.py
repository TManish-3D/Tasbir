from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache

class Settings(BaseSettings):
    # Field names must match .env keys (case-insensitive)
    PROJECT_NAME: str
    DATABASE_URL: str
    SECRET_KEY: str
    ALGORITHM:str
    ACCESS_TOKEN_EXPIRE_MINUTES:int
    REFRESH_TOKEN_EXPIRE_DAYS :int
    POSTGRES_USER:str
    POSTGRES_PASSWORD:str
    POSTGRES_DB:str
    
    
    # Load from the .env file
    model_config = SettingsConfigDict(env_file=".env")

# Use lru_cache so we don't read the file every time we need a setting
@lru_cache()
def get_settings():
    return Settings()

settings = get_settings()


