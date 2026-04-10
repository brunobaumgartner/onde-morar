import json

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.repositories.regiao_repository import (
    listar_camadas,
    listar_municipios,
    listar_regioes,
    listar_regioes_com_score,
    montar_heatmap,
    obter_regiao,
)
from app.schemas.regiao import AppConfig, CalculoScoreRequest, FiltrosAtivos, PesosScore, ScoreWeights

router = APIRouter()
api_router = APIRouter(prefix="/api")


def _config_padrao() -> AppConfig:
    return AppConfig()


def _obter_config_do_banco(db: Session) -> AppConfig:
    linha = db.execute(text("SELECT config_json FROM app_config WHERE id = 1")).first()
    if linha is None:
        return _config_padrao()
    return AppConfig.model_validate(json.loads(linha.config_json))


def _salvar_configuracao(db: Session, config: AppConfig) -> None:
    db.execute(
        text(
            """
            INSERT INTO app_config (id, config_json, updated_at)
            VALUES (1, :config_json, CURRENT_TIMESTAMP)
            ON CONFLICT(id) DO UPDATE SET
                config_json = excluded.config_json,
                updated_at = CURRENT_TIMESTAMP
            """
        ),
        {"config_json": config.model_dump_json()},
    )
    db.commit()


@api_router.get("/regioes")
def listar_regioes_api(
    tipo_regiao: str | None = Query(default=None),
    municipio: str | None = Query(default=None),
    zoom: int | None = Query(default=None),
    db: Session = Depends(get_db),
) -> list[dict]:
    return listar_regioes(db, tipo_regiao=tipo_regiao, municipio=municipio, zoom=zoom)


@api_router.get("/heatmap")
def obter_heatmap_api(
    tipo_regiao: str | None = Query(default="regiao_analitica"),
    municipio: str | None = Query(default=None),
    zoom: int | None = Query(default=None),
    peso_seguranca: float = Query(default=1.0, ge=0),
    peso_transporte: float = Query(default=1.0, ge=0),
    peso_preco: float = Query(default=1.0, ge=0),
    peso_comercio: float = Query(default=1.0, ge=0),
    peso_saude: float = Query(default=1.0, ge=0),
    filtro_seguranca: bool = Query(default=True),
    filtro_transporte: bool = Query(default=True),
    filtro_preco: bool = Query(default=True),
    filtro_comercio: bool = Query(default=True),
    filtro_saude: bool = Query(default=True),
    db: Session = Depends(get_db),
) -> list[dict]:
    consulta = CalculoScoreRequest(
        tipo_regiao=tipo_regiao,
        municipio=municipio,
        zoom=zoom,
        pesos=PesosScore(
            seguranca=peso_seguranca,
            transporte=peso_transporte,
            preco=peso_preco,
            comercio=peso_comercio,
            saude=peso_saude,
        ),
        filtros_ativos=FiltrosAtivos(
            seguranca=filtro_seguranca,
            transporte=filtro_transporte,
            preco=filtro_preco,
            comercio=filtro_comercio,
            saude=filtro_saude,
        ),
    )
    return montar_heatmap(db, consulta)


@api_router.post("/score/calcular")
def calcular_score_api(consulta: CalculoScoreRequest, db: Session = Depends(get_db)) -> list[dict]:
    return listar_regioes_com_score(db, consulta)


@api_router.get("/regioes/{id_regiao}")
def obter_regiao_api(id_regiao: int, db: Session = Depends(get_db)) -> dict:
    regiao = obter_regiao(db, id_regiao)
    if regiao is None:
        raise HTTPException(status_code=404, detail="Regiao nao encontrada")
    return regiao


@api_router.get("/municipios")
def listar_municipios_api(db: Session = Depends(get_db)) -> list[dict]:
    return listar_municipios(db)


@api_router.get("/camadas")
def listar_camadas_api() -> list[dict]:
    return listar_camadas()


@api_router.get("/config")
def obter_config_api(db: Session = Depends(get_db)) -> AppConfig:
    return _obter_config_do_banco(db)


@api_router.put("/config")
def salvar_config_api(config: AppConfig, db: Session = Depends(get_db)) -> AppConfig:
    _salvar_configuracao(db, config)
    return config


router.include_router(api_router)


# Aliases temporarios para manter compatibilidade com a versao anterior.
@router.get("/regioes")
def listar_regioes_legado(db: Session = Depends(get_db)) -> list[dict]:
    return listar_regioes_api(db=db)


@router.get("/heatmap")
def obter_heatmap_legado(db: Session = Depends(get_db)) -> list[dict]:
    return obter_heatmap_api(db=db)


@router.post("/score")
def calcular_score_legado(pesos: ScoreWeights, db: Session = Depends(get_db)) -> list[dict]:
    consulta = CalculoScoreRequest(pesos=pesos.para_pesos_score())
    return listar_regioes_com_score(db, consulta)


@router.get("/detalhe/{id_regiao}")
def obter_detalhe_legado(id_regiao: int, db: Session = Depends(get_db)) -> dict:
    return obter_regiao_api(id_regiao, db)


@router.get("/config")
def obter_config_legado(db: Session = Depends(get_db)) -> AppConfig:
    return obter_config_api(db)


@router.put("/config")
def salvar_config_legado(config: AppConfig, db: Session = Depends(get_db)) -> AppConfig:
    return salvar_config_api(config, db)
