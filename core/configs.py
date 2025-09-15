from typing import ClassVar
from pydantic_settings import BaseSettings
from sqlalchemy.ext.declarative import declarative_base

class Settings(BaseSettings):
    API_V1_STR: str = '/api/v1'
    DB_URL: str = "mysql+aiomysql://root:root@localhost:3306/cursos"

    DBBaseModel: ClassVar = declarative_base()

    model_config = {
        "case_sensitive": True
    }

settings = Settings()
