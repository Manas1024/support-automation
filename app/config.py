from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    APP_NAME: str = "support-automation"
    ENV: str = "dev"

    # Upstash Redis TLS URL
    REDIS_URL: str

    RATE_LIMIT_RPS: int = 5

settings = Settings()
