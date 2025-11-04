import os


class Settings:
    api_key: str = os.getenv("API_KEY", "secret-key")
    database_url: str = os.getenv("DATABASE_URL", "sqlite+pysqlite:///./app.db")


settings = Settings()


