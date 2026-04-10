from pathlib import Path

import geopandas as gpd

from importadores.importador_base import ImportadorBase, ResultadoImportacao


class ImportadorOpenStreetMap(ImportadorBase):
    fonte = "OpenStreetMap"

    def importar(self, caminho: Path) -> ResultadoImportacao:
        camada = gpd.read_file(caminho).to_crs(epsg=4326)
        return ResultadoImportacao(self.fonte, caminho, len(camada))
