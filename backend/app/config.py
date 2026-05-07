from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    app_secret_key: str = "changeme-replace-with-64-char-hex"
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 1440

    mysql_host: str = "localhost"
    mysql_port: int = 3306
    mysql_database: str = "alieats"
    mysql_username: str = "root"
    mysql_password: str = "password"

    google_places_api_key: str = ""
    google_maps_api_key: str = ""

    azure_storage_connection_string: str = ""
    azure_storage_container: str = "avatars"

    tax_rate: float = 0.08
    delivery_fee_base: float = 2.99
    delivery_fee_per_km: float = 0.50
    free_delivery_threshold: float = 30.00

    allowed_origins: str = "http://localhost:5173"
    environment: str = "development"
    use_sqlite: bool = False

    @property
    def database_url(self) -> str:
        return (
            f"mysql+pymysql://{self.mysql_username}:{self.mysql_password}"
            f"@{self.mysql_host}:{self.mysql_port}/{self.mysql_database}"
        )

    @property
    def cors_origins(self) -> list[str]:
        return [o.strip() for o in self.allowed_origins.split(",")]

    class Config:
        env_file = ".env"
        extra = "ignore"


@lru_cache()
def get_settings() -> Settings:
    return Settings()
