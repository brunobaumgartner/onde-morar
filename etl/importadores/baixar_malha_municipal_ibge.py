from pathlib import Path

import requests


def montar_url_malha_municipal(ano: int = 2025, uf: str = "RJ") -> str:
    return (
        "https://geoftp.ibge.gov.br/organizacao_do_territorio/malhas_territoriais/"
        f"malhas_municipais/municipio_{ano}/UFs/{uf}/{uf}_Municipios_{ano}.zip"
    )


def baixar_malha_municipal_ibge(destino: Path, ano: int = 2025, uf: str = "RJ") -> Path:
    destino.parent.mkdir(parents=True, exist_ok=True)
    url = montar_url_malha_municipal(ano=ano, uf=uf)
    resposta = requests.get(url, timeout=120)
    resposta.raise_for_status()
    destino.write_bytes(resposta.content)
    return destino

