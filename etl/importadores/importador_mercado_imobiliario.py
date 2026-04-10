from pathlib import Path

import pandas as pd

from importadores.importador_base import ImportadorBase, ResultadoImportacao


class ImportadorMercadoImobiliario(ImportadorBase):
    fonte = "Mercado imobiliario"

    def importar(self, caminho: Path) -> ResultadoImportacao:
        anuncios = pd.read_csv(caminho)
        return ResultadoImportacao(self.fonte, caminho, len(anuncios))
