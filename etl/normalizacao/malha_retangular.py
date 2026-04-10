from dataclasses import dataclass


@dataclass(frozen=True)
class BoundingBox:
    longitude_minima: float
    latitude_minima: float
    longitude_maxima: float
    latitude_maxima: float


def gerar_celulas_retangulares(bbox: BoundingBox, linhas: int, colunas: int) -> list[BoundingBox]:
    largura = (bbox.longitude_maxima - bbox.longitude_minima) / colunas
    altura = (bbox.latitude_maxima - bbox.latitude_minima) / linhas
    celulas: list[BoundingBox] = []

    for linha in range(linhas):
        for coluna in range(colunas):
            longitude_minima = bbox.longitude_minima + coluna * largura
            latitude_minima = bbox.latitude_minima + linha * altura
            celulas.append(
                BoundingBox(
                    longitude_minima=longitude_minima,
                    latitude_minima=latitude_minima,
                    longitude_maxima=longitude_minima + largura,
                    latitude_maxima=latitude_minima + altura,
                )
            )

    return celulas
