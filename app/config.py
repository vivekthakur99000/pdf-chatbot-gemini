from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "PDF Chatbot"
    debug: bool = False
    database_url: str = "sqlite:///./app.db"
    secret_key: str                      # no default = REQUIRED
    access_token_minutes: int = 60


settings = Settings()
