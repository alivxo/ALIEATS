from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from app.config import get_settings

settings = get_settings()


class Base(DeclarativeBase):
    pass


def _build_engine():
    url = settings.database_url

    # SQLite fallback for local dev (set USE_SQLITE=true in .env)
    if settings.use_sqlite:
        sqlite_url = "sqlite:///./alieats.db"
        eng = create_engine(
            sqlite_url,
            connect_args={"check_same_thread": False},
            echo=settings.environment == "development",
        )
        print("  [DB] Using SQLite (local dev mode)")
        return eng

    # MSSQL (production / Azure SQL)
    eng = create_engine(
        url,
        pool_pre_ping=True,
        pool_recycle=3600,
        echo=settings.environment == "development",
        connect_args={"timeout": 10},
    )
    return eng


engine = _build_engine()
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def create_tables():
    from app.models import user, restaurant, menu_item, cart, order  # noqa
    Base.metadata.create_all(bind=engine)
