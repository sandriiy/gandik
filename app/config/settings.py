from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str
    app_env: str
    app_base_url: str | None = None

    openai_api_key: str | None = None

    x_client_id: str
    x_client_secret: str
    x_access_token: str | None = None
    x_refresh_token: str | None = None
    x_token_type: str = "bearer"
    x_scopes: str | None = None
    x_token_store: str = "file"
    x_token_file: str = "/run/secrets/x_tokens.json"

    postgres_db: str
    postgres_user: str
    postgres_password: str
    postgres_host: str
    postgres_port: int
    database_url: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()