from pathlib import Path

import pytesseract  # type: ignore
from numpy import ndarray

from aconsys.ocr.entities import OCREngine


class TesseractEngine(OCREngine):
    def __init__(self, executable_path: Path):
        pytesseract.pytesseract.tesseract_cmd = str(executable_path)

    def extract(self, image: ndarray, lang: str, config: str) -> str:
        return pytesseract.image_to_string(image, lang=lang, config=config)
