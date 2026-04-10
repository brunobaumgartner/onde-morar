import pandas as pd


def normalizar_serie(serie: pd.Series) -> pd.Series:
    minimo = serie.min()
    maximo = serie.max()
    if maximo == minimo:
        return pd.Series([50] * len(serie), index=serie.index)
    return ((serie - minimo) / (maximo - minimo) * 100).round(2)


def calcular_score(df: pd.DataFrame, pesos: dict[str, float] | None = None) -> pd.DataFrame:
    pesos = pesos or {
        "seguranca": 1,
        "transporte": 1,
        "preco": 1,
        "comercio": 1,
        "saude": 1,
    }
    total = sum(pesos.values()) or 1
    df = df.copy()
    df["score_final"] = (
        df["seguranca"] * pesos["seguranca"]
        + df["transporte"] * pesos["transporte"]
        + df["preco"] * pesos["preco"]
        + df["comercio"] * pesos["comercio"]
        + df["saude"] * pesos["saude"]
    ) / total
    df["score_final"] = df["score_final"].round(2)
    return df

