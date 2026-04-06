from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file="../../.env", env_prefix="AGENT_", extra="ignore")

    openai_api_base_url: str = "https://api.openai.com/v1"
    openai_api_key: str
    openai_model: str = "gpt-4o"
    rag_api_url: str = "http://localhost:8002/api"
    langfuse_public_key: str = ""
    langfuse_secret_key: str = ""
    langfuse_base_url: str = "http://localhost:3000"
    database_url: str = "postgresql://agent:agent@127.0.0.1:5434/agent"


settings = Settings()  # ty: ignore[missing-argument]
