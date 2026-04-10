from pathlib import Path

import geopandas as gpd

from importadores.importador_base import ImportadorBase, ResultadoImportacao


class ImportadorIBGE(ImportadorBase):
    fonte = "IBGE"

    def importar(self, caminho: Path) -> ResultadoImportacao:
        malha = gpd.read_file(caminho).to_crs(epsg=4326)
        return ResultadoImportacao(self.fonte, caminho, len(malha))
