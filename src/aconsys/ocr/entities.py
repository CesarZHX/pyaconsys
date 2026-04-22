from abc import ABC, abstractmethod

from numpy import ndarray


# Interfaz para motores OCR
class OCREngine(ABC):
    @abstractmethod
    def extract(self, image: ndarray, lang: str, config: str) -> str:
        pass
