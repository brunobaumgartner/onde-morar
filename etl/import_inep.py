import pandas as pd


def importar_escolas_inep(caminho_csv: str) -> pd.DataFrame:
    colunas = ["NO_ENTIDADE", "CO_MUNICIPIO", "QT_MAT_BAS", "LATITUDE", "LONGITUDE"]
    return pd.read_csv(caminho_csv, sep=";", usecols=lambda col: col in colunas)

