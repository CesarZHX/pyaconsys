from pathlib import Path

from cv2 import imread
from numpy import ndarray

from aconsys.ocr.entities import OCREngine

from .image_processor import ImageProcessor


class PyOcr:
    def __init__(self, engine: OCREngine):
        self.engine = engine

    def process(
        self,
        image_source: Path | ndarray,
        lang: str = "spa",
        config: str = "--psm 4 -c tessedit_char_whitelist=0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ-.",
        coords: list[int] = [0, 0, 0, 0],
    ) -> str:
        # Carga de imagen
        img = (
            image_source
            if isinstance(image_source, ndarray)
            else imread(str(image_source))
        )

        # Preprocesamiento
        processed_img = ImageProcessor.prepare_for_ocr(img, coords)  # type: ignore

        # Extracción vía Engine (Strategy)
        return self.engine.extract(processed_img, lang, config)

    def process_selected_row(
        self,
        image_source: Path | ndarray,
        lang: str = "spa",
        # Cambiamos a --psm 7 porque una fila es una sola línea de texto
        config: str = "--psm 7 --oem 3 -c tessedit_char_whitelist=0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ-.",
    ) -> str:
        """Proceso especializado para detectar y leer la fila marcada en azul."""
        img = (
            image_source
            if isinstance(image_source, ndarray)
            else imread(str(image_source))
        )

        # Usa el nuevo método especializado de ImageProcessor
        processed_img = ImageProcessor.prepare_selected_row(img, 5)  # type: ignore

        return self.engine.extract(processed_img, lang, config)
