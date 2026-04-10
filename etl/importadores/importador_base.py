from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ResultadoImportacao:
    fonte: str
    caminho: Path
    total_registros: int


class ImportadorBase(ABC):
    fonte: str

    @abstractmethod
    def importar(self, caminho: Path) -> ResultadoImportacao:
        raise NotImplementedError
