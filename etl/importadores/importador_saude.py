from pathlib import Path

import pandas as pd

from importadores.importador_base import ImportadorBase, ResultadoImportacao


class ImportadorSaude(ImportadorBase):
    fonte = "Saude"

    def importar(self, caminho: Path) -> ResultadoImportacao:
        unidades = pd.read_csv(caminho)
        return ResultadoImportacao(self.fonte, caminho, len(unidades))
