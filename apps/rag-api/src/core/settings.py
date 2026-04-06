from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file="../../.env", env_prefix="RAG_", extra="ignore")

    mistral_api_key: str = ""
    openai_api_base_url: str = "https://api.openai.com/v1"
    openai_api_key: str
    openai_model: str = "gpt-4o"
    database_url: str = "postgresql://rag:rag@127.0.0.1:5433/rag"
    redis_url: str = "redis://127.0.0.1:6380/0"


settings = Settings()  # ty: ignore[missing-argument]
