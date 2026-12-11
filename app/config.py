from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "PDF Chatbot"
    database_url: str = "sqlite:///./app.db"
    secret_key: str
    access_token_minutes: int = 60

    google_api_key: str
    chat_model: str = "gemini-3.5-flash"
    embedding_model: str = "gemini-embedding-001"

    chroma_dir: str = "./storage/chroma"
    upload_dir: str = "./storage/uploads"
    max_upload_mb: int = 20
    cors_origins: list[str] = [
        "http://localhost:3000", "http://localhost:8501"]


settings = Settings()
