from app.schemas.regiao import FiltrosAtivos, PesosScore


CRITERIOS_SCORE = ("seguranca", "transporte", "preco", "comercio", "saude")


def calcular_score_final_dinamico(
    scores: dict[str, float],
    pesos: PesosScore,
    filtros_ativos: FiltrosAtivos,
) -> float:
    """Calcula score ponderado usando apenas criterios ativos.

    Se nenhum filtro estiver ativo, retorna 0. A funcao e pura para facilitar
    testes unitarios e reuso por endpoints de regioes e heatmap.
    """
    soma_ponderada = 0.0
    soma_pesos = 0.0

    for criterio in CRITERIOS_SCORE:
        if not getattr(filtros_ativos, criterio):
            continue

        peso = getattr(pesos, criterio)
        if peso <= 0:
            continue

        soma_ponderada += float(scores[criterio]) * peso
        soma_pesos += peso

    if soma_pesos == 0:
        return 0.0

    return round(soma_ponderada / soma_pesos, 2)


def pesos_legados_para_pesos_score(pesos_legados) -> PesosScore:
    return pesos_legados.para_pesos_score()
