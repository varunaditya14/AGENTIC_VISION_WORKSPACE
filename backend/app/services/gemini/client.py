from google.genai import Client
from google.genai.types import GenerateContentConfig

from app.core.config import get_settings


def is_gemini_available() -> bool:
    settings = get_settings()
    return settings.gemini_enabled and bool(settings.gemini_api_key.strip())


def get_gemini_client() -> Client:
    settings = get_settings()
    if not is_gemini_available():
        raise RuntimeError("Gemini is not configured. Set GEMINI_ENABLED=true and provide GEMINI_API_KEY.")
    return Client(api_key=settings.gemini_api_key)


def get_default_model_name() -> str:
    settings = get_settings()
    return settings.gemini_model_name


def get_default_generation_config() -> GenerateContentConfig:
    return GenerateContentConfig(
        temperature=0.2,
        top_p=0.95,
    )