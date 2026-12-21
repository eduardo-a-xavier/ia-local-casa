from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    lan_cidr: str = "192.168.1.0/24"
    wireguard_cidr: str = "10.10.0.0/24"

    core_api_port: int = 8000
    jwt_secret_key: str = "changeme-generate-a-real-secret"  # noqa: S105
    jwt_algorithm: str = "HS256"
    jwt_access_token_expire_minutes: int = 30
    jwt_refresh_token_expire_days: int = 14
    database_url: str = "sqlite:////data/ia-local-casa.db"

    ollama_host: str = "http://ollama:11434"
    ollama_model: str = "qwen2.5:14b-instruct-q4_K_M"

    home_assistant_url: str = "http://home-assistant:8123"
    home_assistant_token: str = ""


settings = Settings()
