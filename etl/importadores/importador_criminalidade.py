from pathlib import Path

import pandas as pd

from importadores.importador_base import ImportadorBase, ResultadoImportacao


class ImportadorCriminalidade(ImportadorBase):
    fonte = "Criminalidade"

    def importar(self, caminho: Path) -> ResultadoImportacao:
        ocorrencias = pd.read_csv(caminho)
        return ResultadoImportacao(self.fonte, caminho, len(ocorrencias))
