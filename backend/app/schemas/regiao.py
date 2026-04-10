from pydantic import BaseModel, Field


class PesosScore(BaseModel):
    seguranca: float = Field(default=1.0, ge=0)
    transporte: float = Field(default=1.0, ge=0)
    preco: float = Field(default=1.0, ge=0)
    comercio: float = Field(default=1.0, ge=0)
    saude: float = Field(default=1.0, ge=0)


class FiltrosAtivos(BaseModel):
    seguranca: bool = True
    transporte: bool = True
    preco: bool = True
    comercio: bool = True
    saude: bool = True


class ScoreWeights(BaseModel):
    peso_seg: float = Field(default=1.0, ge=0)
    peso_transp: float = Field(default=1.0, ge=0)
    peso_preco: float = Field(default=1.0, ge=0)
    peso_comercio: float = Field(default=1.0, ge=0)
    peso_saude: float = Field(default=1.0, ge=0)

    def para_pesos_score(self) -> PesosScore:
        return PesosScore(
            seguranca=self.peso_seg,
            transporte=self.peso_transp,
            preco=self.peso_preco,
            comercio=self.peso_comercio,
            saude=self.peso_saude,
        )


class ConsultaRegioes(BaseModel):
    tipo_regiao: str | None = None
    municipio: str | None = None
    zoom: int | None = None


class CalculoScoreRequest(BaseModel):
    pesos: PesosScore = Field(default_factory=PesosScore)
    filtros_ativos: FiltrosAtivos = Field(default_factory=FiltrosAtivos)
    tipo_regiao: str | None = "regiao_analitica"
    municipio: str | None = None
    zoom: int | None = None


class MapConfig(BaseModel):
    centro_lat: float = -22.86
    centro_lng: float = -43.28
    zoom: int = Field(default=9, ge=5, le=15)


class AppConfig(BaseModel):
    nome_projeto: str = "Onde Morar"
    estado: str = "RJ"
    municipios: str = "Belford Roxo, Duque de Caxias, Nova Iguacu, Rio de Janeiro, Sao Goncalo"
    fonte_dados: str = "mock"
    pesos: ScoreWeights = Field(default_factory=ScoreWeights)
    mapa: MapConfig = Field(default_factory=MapConfig)
