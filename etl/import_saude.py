import pandas as pd


def importar_unidades_saude(caminho_csv: str) -> pd.DataFrame:
    return pd.read_csv(caminho_csv)

