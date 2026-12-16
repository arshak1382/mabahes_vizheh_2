from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    ai_base_url: str = "https://api.gapgpt.ir/v1"
    ai_api_key: str = ""
    ai_model: str = "deepseek-v4.1-flash"
    request_timeout: float = 60.0


settings = Settings()