import geopandas as gpd


def importar_ibge(caminho: str) -> gpd.GeoDataFrame:
    """Le malhas do IBGE em formato suportado pelo GeoPandas."""
    gdf = gpd.read_file(caminho)
    return gdf.to_crs(epsg=4326)

