from pathlib import Path
from pydantic_settings import BaseSettings

BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    # Model
    MODEL_PATH: str = str(
        BASE_DIR / "models" / "mistral-7b-instruct-v0.1.Q4_K_M.gguf"
    )
    MAX_NEW_TOKENS: int = 512
    TEMPERATURE: float = 0.7
    CONTEXT_LENGTH: int = 2048
    GPU_LAYERS: int = 0

    # App
    APP_TITLE: str = "Mistral AI Chat"
    LOG_LEVEL: str = "INFO"
    LOG_FILE: str = str(BASE_DIR / "logs" / "app.log")

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()
