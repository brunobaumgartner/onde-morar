from sqlalchemy import ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class RegiaoAnalitica(Base):
    __tablename__ = "regiao_analitica"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nome: Mapped[str] = mapped_column(String(160), nullable=False)
    tipo_regiao: Mapped[str] = mapped_column(String(40), nullable=False)
    municipio: Mapped[str] = mapped_column(String(120), nullable=False)
    geometria: Mapped[str] = mapped_column(String(4096), nullable=False)
    centro_latitude: Mapped[float] = mapped_column(Numeric(10, 6), nullable=False)
    centro_longitude: Mapped[float] = mapped_column(Numeric(10, 6), nullable=False)
    ativa: Mapped[int] = mapped_column(Integer, nullable=False, default=1)

    score: Mapped["ScoreRegiao"] = relationship(back_populates="regiao", uselist=False)


class ScoreRegiao(Base):
    __tablename__ = "score_regiao"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    id_regiao: Mapped[int] = mapped_column(ForeignKey("regiao_analitica.id"), nullable=False)
    score_seguranca: Mapped[float] = mapped_column(Numeric(5, 2), nullable=False)
    score_transporte: Mapped[float] = mapped_column(Numeric(5, 2), nullable=False)
    score_preco: Mapped[float] = mapped_column(Numeric(5, 2), nullable=False)
    score_comercio: Mapped[float] = mapped_column(Numeric(5, 2), nullable=False)
    score_saude: Mapped[float] = mapped_column(Numeric(5, 2), nullable=False)
    score_final_base: Mapped[float] = mapped_column(Numeric(5, 2), nullable=False)
    data_referencia: Mapped[str] = mapped_column(String(20), nullable=False)

    regiao: Mapped[RegiaoAnalitica] = relationship(back_populates="score")
