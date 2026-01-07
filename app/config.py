from pydantic_settings import BaseSettings
import os

class Settings(BaseSettings):
    API_KEY: str
    UPLOAD_DIR: str
    MAX_FILE_SIZE: int = 5 * 1024 * 1024  # 5MB

    class Config:
        env_file = ".env"

settings = Settings()

# Ensure upload directory exists
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
