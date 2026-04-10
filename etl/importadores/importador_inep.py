from pathlib import Path

import pandas as pd

from importadores.importador_base import ImportadorBase, ResultadoImportacao


class ImportadorINEP(ImportadorBase):
    fonte = "INEP"

    def importar(self, caminho: Path) -> ResultadoImportacao:
        escolas = pd.read_csv(caminho, sep=";")
        return ResultadoImportacao(self.fonte, caminho, len(escolas))
