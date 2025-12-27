from sqlalchemy import create_engine, MetaData
from databases import Database
import os

# Use environment variable to switch between SQLite and PostgreSQL
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./database.db")

# SQLAlchemy engine
if DATABASE_URL.startswith("sqlite"):
    engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
else:
    engine = create_engine(DATABASE_URL)
metadata = MetaData()

# Async database instance
database = Database(DATABASE_URL)
