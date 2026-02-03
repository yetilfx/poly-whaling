from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "Poly Whaling"
    VERSION: str = "0.1.0"
    API_V1_STR: str = "/api/v1"

    # CORS
    CORS_ORIGINS: list[str] = ["http://localhost:3000", "http://localhost:5173"]

    # Database (SQLite with WAL mode)
    DATABASE_URL: str = "sqlite:///./data/app.db"

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
