from sqlalchemy import create_engine, Engine, text
from sqlalchemy.engine import URL
from src.config import DatabaseSettings
from contextlib import contextmanager
from typing import Generator
from src.logger import get_logger

logger = get_logger(__name__)

def build_engine(settings:DatabaseSettings) -> Engine:
    url = URL.create(
        drivername="postgresql+psycopg2",
        username=settings.user,
        password=settings.password,
        host=settings.host,
        port=settings.port,
        database=settings.name
    )
    return create_engine(url, pool_pre_ping=True)

def check_connection(engine:Engine) -> str:
    with engine.connect() as koneksi:
        hasil = koneksi.execute(text("SELECT version()")).scalar()
        return hasil

@contextmanager
def database_engine(settings:DatabaseSettings) -> Generator[Engine, None, None]:
    engine = build_engine(settings)
    try:
        yield engine
    finally:
        engine.dispose()
        logger.info("engine ditutup")