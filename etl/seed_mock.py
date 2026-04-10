from pathlib import Path

from sqlalchemy import create_engine, text

from config import DATABASE_URL


def _statements(sql: str) -> list[str]:
    return [statement.strip() for statement in sql.split(";") if statement.strip()]


def seed() -> None:
    engine = create_engine(DATABASE_URL)
    seed_sql = Path("/app/database/seed.sql")
    if not seed_sql.exists():
        seed_sql = Path(__file__).resolve().parents[1] / "database" / "seed.sql"

    with engine.begin() as conn:
        for statement in _statements(seed_sql.read_text(encoding="utf-8")):
            conn.execute(text(statement))


if __name__ == "__main__":
    seed()
