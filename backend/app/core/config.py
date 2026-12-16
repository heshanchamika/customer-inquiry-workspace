from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Customer Inquiry Workspace Server"
    APP_VERSION: str = "1.0.0"

    DATABASE_URL: str

    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    STAFF_1_EMAIL: str | None = None
    STAFF_1_NAME: str | None = None
    STAFF_1_PASSWORD: str | None = None
    STAFF_1_ROLE: str = "admin"

    STAFF_2_EMAIL: str | None = None
    STAFF_2_NAME: str | None = None
    STAFF_2_PASSWORD: str | None = None
    STAFF_2_ROLE: str = "employee"


settings = Settings()
