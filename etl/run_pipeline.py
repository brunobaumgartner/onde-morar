from pathlib import Path

from calculate_scores import calcular_score
from importadores.importador_criminalidade import ImportadorCriminalidade
from importadores.importador_inep import ImportadorINEP
from importadores.importador_mercado_imobiliario import ImportadorMercadoImobiliario
from importadores.importador_saude import ImportadorSaude
from servicos.preparacao_dados_reais import executar_importadores


def main() -> None:
    pasta_fontes = Path(__file__).parent / "fontes"
    importadores = [
        ImportadorINEP(),
        ImportadorSaude(),
        ImportadorCriminalidade(),
        ImportadorMercadoImobiliario(),
    ]
    resultados = executar_importadores(importadores, pasta_fontes)

    print("Pipeline ETL pronto. Os mocks continuam em database/seed.sql.")
    print(f"Fontes importadas: {len(resultados)}")
    print("Modulo de calculo de score disponivel:", calcular_score.__name__)


if __name__ == "__main__":
    main()
