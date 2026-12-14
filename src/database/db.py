from sqlalchemy import create_engine, event, MetaData
from sqlalchemy.engine import URL, Engine, make_url
from sqlalchemy.orm import sessionmaker, Session

from collections.abc import Iterator

from core.io_file import CONFIG_DIR
from .schemas import Base

DB_URL = f"sqlite:///{CONFIG_DIR}/database.db"

def _configure_db(url: URL, kwargs: dict):
    
    connect_args = kwargs.setdefault("connect_args", {})
    connect_args["check_same_thread"] = False
    connect_args.setdefault("autocommit", False)

def _enable_sqlite_fk(engine: Engine) -> None:
    """Activa las foreign keys en cada conexion; sqlite no las aplica por defecto.

    El PRAGMA se ignora dentro de una transaccion, por eso se ejecuta en autocommit.
    """
    @event.listens_for(engine, "connect")
    def _set_pragma(dbapi_conn, _record):
        previous = dbapi_conn.autocommit
        dbapi_conn.autocommit = True
        try:
            dbapi_conn.execute("PRAGMA foreign_keys=ON")
        finally:
            dbapi_conn.autocommit = previous

def build_db_engine(url: str | URL, echo: bool = False, **kwargs):

    url = make_url(url)
    backend = url.get_backend_name()

    _configure_db(url, kwargs)

    engine = create_engine(url, echo=echo, **kwargs)
    Base.metadata.create_all(bind=engine)

    _enable_sqlite_fk(engine)   

    return engine

def build_session(engine: Engine) -> sessionmaker:
    
    return sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


db_engine = build_db_engine(DB_URL, echo=False)
SessionLocal = build_session(db_engine)

def get_db() -> Session:
    return SessionLocal()
    
