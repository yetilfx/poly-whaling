"""
Database configuration with SQLite WAL mode for parallel access.
"""

from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker, declarative_base

from app.core.config import settings

# Create engine with SQLite optimizations
engine = create_engine(
    settings.DATABASE_URL,
    connect_args={
        "check_same_thread": False,  # Allow multi-thread access
        "timeout": 30,  # Connection timeout in seconds
    },
    pool_pre_ping=True,
    echo=False,  # Set to True for SQL debugging
)


# Enable WAL mode and performance optimizations
@event.listens_for(engine, "connect")
def set_sqlite_pragma(dbapi_connection, connection_record):
    """Configure SQLite pragmas for optimal performance."""
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA journal_mode=WAL")  # Enable WAL mode
    cursor.execute("PRAGMA synchronous=NORMAL")  # Balanced durability/speed
    cursor.execute("PRAGMA cache_size=-64000")  # 64MB cache
    cursor.execute("PRAGMA foreign_keys=ON")  # Enable foreign key constraints
    cursor.execute("PRAGMA busy_timeout=5000")  # 5s busy timeout
    cursor.execute("PRAGMA temp_store=MEMORY")  # Store temp tables in memory
    cursor.close()


# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()


def get_db():
    """Dependency for getting database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """Initialize database tables."""
    Base.metadata.create_all(bind=engine)
