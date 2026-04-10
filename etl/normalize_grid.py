import geopandas as gpd


def normalizar_para_malha(regioes: gpd.GeoDataFrame, camadas: list[gpd.GeoDataFrame]) -> gpd.GeoDataFrame:
    """Conta intersecoes por regiao para criar atributos comparaveis."""
    resultado = regioes.copy()
    for indice, camada in enumerate(camadas):
        camada = camada.to_crs(regioes.crs)
        join = gpd.sjoin(camada, regioes[["id", "geometry"]], predicate="intersects")
        contagem = join.groupby("id").size().rename(f"camada_{indice}_count")
        resultado = resultado.merge(contagem, on="id", how="left")
        resultado[f"camada_{indice}_count"] = resultado[f"camada_{indice}_count"].fillna(0)
    return resultado

