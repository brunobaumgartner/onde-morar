from pathlib import Path

from importadores.importador_base import ImportadorBase, ResultadoImportacao


def executar_importadores(importadores: list[ImportadorBase], pasta_fontes: Path) -> list[ResultadoImportacao]:
    resultados: list[ResultadoImportacao] = []
    for importador in importadores:
        caminho = pasta_fontes / f"{importador.fonte.lower().replace(' ', '_')}.csv"
        if caminho.exists():
            resultados.append(importador.importar(caminho))
    return resultados
