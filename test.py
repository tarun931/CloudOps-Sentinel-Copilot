from src.config import get_settings

settings = get_settings()

print("OPENAI_API_KEY:", settings.openai_api_key)