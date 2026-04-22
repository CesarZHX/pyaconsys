from pathlib import Path
from time import sleep

from cv2 import COLOR_RGB2BGR, cvtColor
from numpy import array, ndarray
from PIL.Image import Image  # type: ignore
from PIL.ImageGrab import grab  # type: ignore
from uiautomation import Control, Rect, SendKeys  # type: ignore

from aconsys.ocr.infrastructure.pyocr import PyOcr
from aconsys.ocr.infrastructure.tesseract_engine import TesseractEngine
from aconsys.views.select_company.controls import COMPANY_GROUP, SELECT_COMPANY_WINDOW


class SelectCompanyWindow:

    def __init__(self, tesseract_path: Path) -> None:
        self.engine = TesseractEngine(tesseract_path)

    def __take_screenshot(self, control: Control) -> Image:
        coords: Rect = control.BoundingRectangle
        img: Image = grab(bbox=(coords.left, coords.top, coords.right, coords.bottom))
        return img

    def __img_to_ndarry(self, img: Image) -> ndarray:
        img_cv: ndarray = cvtColor(array(img), COLOR_RGB2BGR)
        return img_cv

    def select_company(self, company_name: str) -> None:
        if not SELECT_COMPANY_WINDOW.Exists(15):
            raise RuntimeError("Select Company window did not appear.")

        companies_area = COMPANY_GROUP.PaneControl(
            searchDepth=1, ClassName="TL50.ApexList32.20"
        ).PaneControl(searchDepth=1, ClassName="TL50.ApexList32.20")

        SELECT_COMPANY_WINDOW.SetActive()

        companies_area.SetFocus()

        # 2. Inicialización de herramientas (Idealmente esto vendría de self o inyectado)

        ocr_tool: PyOcr = PyOcr(engine=self.engine)

        last_company_detected = ""

        while True:
            SendKeys("{DOWN}")
            sleep(0.5)
            # 1. Captura y OCR
            screenshot: Image = self.__take_screenshot(companies_area)
            raw_text: str = ocr_tool.process_selected_row(
                image_source=self.__img_to_ndarry(screenshot)
            )
            # 2. Limpieza de texto
            temp = "".join(c for c in raw_text if c.isalpha() or c.isspace())
            company_selected = " ".join(temp.split())
            # A. ¿Es la empresa que buscamos?
            if company_selected == company_name:
                SendKeys("{ENTER}")
                break
            # B. ¿Estamos estancados? (Llegamos al final de la lista)
            if company_selected == last_company_detected:
                # Si la de ahora es igual a la anterior, es que el {DOWN} ya no baja más
                raise ValueError(f"Error: company not found'{company_name}'.")

            # C. Si no es ninguna de las anteriores, seguimos bajando
            last_company_detected = (
                company_selected  # Guardamos para la siguiente vuelta
            )
            sleep(0.3)
