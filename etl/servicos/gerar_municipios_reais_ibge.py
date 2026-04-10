import json
from pathlib import Path

import geopandas as gpd

from importadores.baixar_malha_municipal_ibge import baixar_malha_municipal_ibge

MUNICIPIOS_ALVO = {
    "Belford Roxo",
    "Duque de Caxias",
    "Nova Iguaçu",
    "Rio de Janeiro",
    "São Gonçalo",
}


def _detectar_coluna_nome(colunas: list[str]) -> str:
    candidatas = ["NM_MUN", "nome", "NOME", "municipio", "NM_MUNICIP"]
    for candidata in candidatas:
        if candidata in colunas:
            return candidata
    raise ValueError(f"Nao foi possivel detectar a coluna de nome do municipio. Colunas: {colunas}")


def _acentuar(nome: str) -> str:
    equivalencias = {
        "Nova Iguacu": "Nova Iguaçu",
        "Sao Goncalo": "São Gonçalo",
    }
    return equivalencias.get(nome, nome)


def gerar_arquivo_municipios_reais(
    pasta_raiz: Path,
    ano_malha: int = 2025,
    uf: str = "RJ",
    simplificar_tolerancia: float = 0.0015,
) -> Path:
    pasta_fontes = pasta_raiz / "etl" / "fontes"
    arquivo_zip = pasta_fontes / f"{uf.lower()}_municipios_{ano_malha}.zip"
    arquivo_saida = pasta_raiz / "database" / "municipios_ibge_rj.json"

    if not arquivo_zip.exists():
        baixar_malha_municipal_ibge(arquivo_zip, ano=ano_malha, uf=uf)

    malha = gpd.read_file(f"zip://{arquivo_zip.as_posix()}").to_crs(epsg=4326)
    coluna_nome = _detectar_coluna_nome(list(malha.columns))
    malha["nome_normalizado"] = malha[coluna_nome].astype(str).map(_acentuar)
    malha = malha[malha["nome_normalizado"].isin(MUNICIPIOS_ALVO)].copy()
    malha["geometry"] = malha.geometry.simplify(simplificar_tolerancia, preserve_topology=True)
    malha["centroide"] = malha.geometry.centroid

    registros = []
    for _, linha in malha.iterrows():
        geometria = json.loads(linha.geometry.to_json())
        registros.append(
            {
                "nome": linha["nome_normalizado"],
                "tipo_regiao": "municipio",
                "municipio": linha["nome_normalizado"],
                "geometria": geometria,
                "centro_latitude": float(linha["centroide"].y),
                "centro_longitude": float(linha["centroide"].x),
                "ativa": 1,
                "fonte": f"IBGE Malha Municipal {ano_malha}",
            }
        )

    arquivo_saida.write_text(json.dumps(registros, ensure_ascii=False, indent=2), encoding="utf-8")
    return arquivo_saida


if __name__ == "__main__":
    raiz = Path(__file__).resolve().parents[2]
    saida = gerar_arquivo_municipios_reais(raiz)
    print(f"Arquivo gerado: {saida}")
