from functools import lru_cache
from pydantic import BaseModel
from dotenv import load_dotenv
import os

load_dotenv()


class Settings(BaseModel):
    openai_api_key: str
    openai_model: str = "gpt-5.1-mini"

    jwt_secret: str
    jwt_algorithm: str = "HS256"

    database_url: str | None = None

    class Config:
        arbitrary_types_allowed = True


@lru_cache
def get_settings() -> Settings:
    return Settings(
        openai_api_key=os.getenv("OPENAI_API_KEY", ""),
        openai_model=os.getenv("OPENAI_MODEL", "gpt-5.1-mini"),
        jwt_secret=os.getenv("JWT_SECRET", "changeme"),
        jwt_algorithm=os.getenv("JWT_ALGORITHM", "HS256"),
        database_url=os.getenv("DATABASE_URL"),
    )


settings = get_settings()
