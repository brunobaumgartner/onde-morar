import json
from typing import Any

from sqlalchemy import text
from sqlalchemy.orm import Session

from app.schemas.regiao import CalculoScoreRequest, FiltrosAtivos, PesosScore
from app.services.score_service import calcular_score_final_dinamico


SELECT_REGIOES = """
    SELECT
        r.id,
        r.nome,
        r.tipo_regiao,
        r.municipio,
        r.geometria,
        r.centro_latitude,
        r.centro_longitude,
        r.ativa,
        s.id AS id_score,
        s.score_seguranca,
        s.score_transporte,
        s.score_preco,
        s.score_comercio,
        s.score_saude,
        s.score_final_base,
        s.data_referencia
    FROM regiao_analitica r
    JOIN score_regiao s ON s.id_regiao = r.id
"""


def _tipo_por_zoom(zoom: int | None) -> str | None:
    if zoom is None:
        return None
    if zoom <= 8:
        return "municipio"
    if zoom <= 11:
        return "regiao_analitica"
    return "celula_mapa"


def _filtros_sql(tipo_regiao: str | None, municipio: str | None, zoom: int | None) -> tuple[str, dict[str, Any]]:
    tipo_final = tipo_regiao or _tipo_por_zoom(zoom)
    clausulas = ["r.ativa = 1"]
    parametros: dict[str, Any] = {}

    if tipo_final:
        clausulas.append("r.tipo_regiao = :tipo_regiao")
        parametros["tipo_regiao"] = tipo_final

    if municipio:
        clausulas.append("r.municipio = :municipio")
        parametros["municipio"] = municipio

    return " WHERE " + " AND ".join(clausulas), parametros


def _linha_para_regiao(linha, score_final: float | None = None) -> dict:
    dados = dict(linha._mapping)
    geometria = dados.pop("geometria")
    dados["geometria"] = json.loads(geometria) if isinstance(geometria, str) else geometria
    dados["ativa"] = bool(dados["ativa"])
    dados["score_final"] = float(score_final if score_final is not None else dados["score_final_base"])
    for chave in (
        "centro_latitude",
        "centro_longitude",
        "score_seguranca",
        "score_transporte",
        "score_preco",
        "score_comercio",
        "score_saude",
        "score_final_base",
    ):
        dados[chave] = float(dados[chave])
    return dados


def _scores_da_linha(linha) -> dict[str, float]:
    return {
        "seguranca": float(linha.score_seguranca),
        "transporte": float(linha.score_transporte),
        "preco": float(linha.score_preco),
        "comercio": float(linha.score_comercio),
        "saude": float(linha.score_saude),
    }


def listar_regioes(
    db: Session,
    tipo_regiao: str | None = None,
    municipio: str | None = None,
    zoom: int | None = None,
    pesos: PesosScore | None = None,
    filtros_ativos: FiltrosAtivos | None = None,
) -> list[dict]:
    where_sql, parametros = _filtros_sql(tipo_regiao, municipio, zoom)
    linhas = db.execute(text(f"{SELECT_REGIOES}{where_sql} ORDER BY s.score_final_base DESC"), parametros).all()

    if pesos is None or filtros_ativos is None:
        return [_linha_para_regiao(linha) for linha in linhas]

    regioes = []
    for linha in linhas:
        score_final = calcular_score_final_dinamico(_scores_da_linha(linha), pesos, filtros_ativos)
        regioes.append(_linha_para_regiao(linha, score_final))

    return sorted(regioes, key=lambda regiao: regiao["score_final"], reverse=True)


def listar_regioes_com_score(db: Session, consulta: CalculoScoreRequest) -> list[dict]:
    return listar_regioes(
        db,
        tipo_regiao=consulta.tipo_regiao,
        municipio=consulta.municipio,
        zoom=consulta.zoom,
        pesos=consulta.pesos,
        filtros_ativos=consulta.filtros_ativos,
    )


def obter_regiao(db: Session, id_regiao: int) -> dict | None:
    linha = db.execute(text(f"{SELECT_REGIOES} WHERE r.id = :id_regiao"), {"id_regiao": id_regiao}).first()
    return _linha_para_regiao(linha) if linha else None


def listar_municipios(db: Session) -> list[dict]:
    linhas = db.execute(
        text(
            """
            SELECT municipio, AVG(centro_latitude) AS centro_latitude, AVG(centro_longitude) AS centro_longitude
            FROM regiao_analitica
            WHERE ativa = 1
            GROUP BY municipio
            ORDER BY municipio
            """
        )
    ).all()
    return [
        {
            "nome": linha.municipio,
            "centro_latitude": float(linha.centro_latitude),
            "centro_longitude": float(linha.centro_longitude),
        }
        for linha in linhas
    ]


def listar_camadas() -> list[dict]:
    return [
        {"id": "municipios", "rotulo": "Municipios", "tipo_regiao": "municipio", "modo": "poligono"},
        {"id": "regioes", "rotulo": "Regioes analiticas", "tipo_regiao": "regiao_analitica", "modo": "poligono"},
        {"id": "heatmap", "rotulo": "Heatmap de score", "tipo_regiao": "regiao_analitica", "modo": "heatmap"},
        {"id": "celulas", "rotulo": "Celulas do mapa", "tipo_regiao": "celula_mapa", "modo": "poligono"},
    ]


def montar_heatmap(db: Session, consulta: CalculoScoreRequest) -> list[dict]:
    regioes = listar_regioes_com_score(db, consulta)
    return [
        {
            "id": regiao["id"],
            "latitude": regiao["centro_latitude"],
            "longitude": regiao["centro_longitude"],
            "intensidade": max(0, min(regiao["score_final"] / 100, 1)),
        }
        for regiao in regioes
    ]
