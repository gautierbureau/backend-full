from sqlalchemy import Table, Column, Integer, String, Boolean
from database import metadata

results = Table(
    "results",
    metadata,
    Column("id", Integer, primary_key=True, index=True),
    Column("text", String),
    Column("bool1", Boolean),
    Column("bool2", Boolean),
)
