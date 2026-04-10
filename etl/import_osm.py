import geopandas as gpd


def importar_osm_geojson(caminho_geojson: str) -> gpd.GeoDataFrame:
    """Importa pontos/linhas OSM exportados para GeoJSON, como comercio e transporte."""
    return gpd.read_file(caminho_geojson).to_crs(epsg=4326)

