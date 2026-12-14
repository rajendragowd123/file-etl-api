import os

from dotenv import load_dotenv
from sqlalchemy.engine import URL

load_dotenv()


def build_db_url():
    url = URL.create(
        "mysql+pymysql",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST", "127.0.0.1"),
        port=int(os.getenv("DB_PORT", "3306")),
        database=os.getenv("DB_NAME"),
    )
    return url.render_as_string(hide_password=False)


class Config:
    SQLALCHEMY_DATABASE_URI = build_db_url()


class DevelopmentConfig(Config):
    DEBUG = True


class TestingConfig(Config):
    TESTING = True


def get_config():
    configs = {
        "development": DevelopmentConfig,
        "testing": TestingConfig,
    }
    return configs.get(os.getenv("APP_ENV", "development"), DevelopmentConfig)