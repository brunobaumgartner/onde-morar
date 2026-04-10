import sqlite3
import json
from pathlib import Path

from app.core.config import settings


def _sqlite_path() -> Path | None:
    prefix = "sqlite:///"
    if not settings.database_url.startswith(prefix):
        return None
    return Path(settings.database_url.removeprefix(prefix))


def init_db() -> None:
    db_path = _sqlite_path()
    if db_path is None:
        return

    db_path.parent.mkdir(parents=True, exist_ok=True)
    root = _raiz_projeto()
    init_sql = root / "database" / "init.sql"
    seed_sql = root / "database" / "seed.sql"

    should_seed = not db_path.exists()

    with sqlite3.connect(db_path) as conn:
        if _schema_antigo(conn):
            conn.executescript(
                """
                DROP TABLE IF EXISTS score_regiao;
                DROP TABLE IF EXISTS regiao_analitica;
                DROP TABLE IF EXISTS app_config;
                """
            )
            should_seed = True

        conn.executescript(init_sql.read_text(encoding="utf-8"))
        count = conn.execute("SELECT COUNT(*) FROM regiao_analitica").fetchone()[0]
        if should_seed or count == 0:
            conn.executescript(seed_sql.read_text(encoding="utf-8"))
            _aplicar_municipios_reais_se_disponivel(conn, root)


def _schema_antigo(conn: sqlite3.Connection) -> bool:
    tabela = conn.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table' AND name = 'regiao_analitica'"
    ).fetchone()
    if tabela is None:
        return False

    colunas = {linha[1] for linha in conn.execute("PRAGMA table_info(regiao_analitica)").fetchall()}
    return "tipo_regiao" not in colunas or "centro_latitude" not in colunas


def _raiz_projeto() -> Path:
    arquivo_atual = Path(__file__).resolve()
    for pasta in arquivo_atual.parents:
        if (pasta / "database" / "init.sql").exists():
            return pasta
    return arquivo_atual.parents[3]


def _aplicar_municipios_reais_se_disponivel(conn: sqlite3.Connection, raiz: Path) -> None:
    arquivo_municipios_reais = raiz / "database" / "municipios_ibge_rj.json"
    if not arquivo_municipios_reais.exists():
        return

    municipios = json.loads(arquivo_municipios_reais.read_text(encoding="utf-8"))
    for municipio in municipios:
        conn.execute(
            """
            UPDATE regiao_analitica
            SET geometria = :geometria,
                centro_latitude = :centro_latitude,
                centro_longitude = :centro_longitude
            WHERE tipo_regiao = 'municipio' AND municipio = :municipio
            """,
            {
                "geometria": json.dumps(municipio["geometria"], ensure_ascii=False),
                "centro_latitude": municipio["centro_latitude"],
                "centro_longitude": municipio["centro_longitude"],
                "municipio": municipio["municipio"],
            },
        )
    conn.commit()
