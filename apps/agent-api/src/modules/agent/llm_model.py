import os

from agents.extensions.models.litellm_model import LitellmModel

from src.core.settings import settings

# litellm ignores api_key param for known providers and reads from env vars instead
os.environ["OPENROUTER_API_KEY"] = settings.openai_api_key


def get_model() -> LitellmModel:
    return LitellmModel(
        model=settings.openai_model,
        api_key=settings.openai_api_key,
        base_url=settings.openai_api_base_url,
    )
