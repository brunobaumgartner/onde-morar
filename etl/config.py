import os

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite:///../backend/data/onde_morar.db",
)
