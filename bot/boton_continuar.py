import time
import pyautogui

def click_boton_via_imagen(
    ruta_boton_img: str,
    region: tuple = None,
    timeout: float = 10.0,
    confidence: float = 0.9
) -> None:
    """
    Localiza la imagen del botón y hace clic directamente sobre ella.

    :param ruta_boton_img: Ruta de la imagen del botón.
    :param region: Región (x, y, ancho, alto) para acotar la búsqueda.
    :param timeout: Tiempo máximo de espera para encontrar el botón.
    :param confidence: Nivel de confianza para locateOnScreen (0.0–1.0).
    """
    start = time.time()
    while time.time() - start < timeout:
        boton = pyautogui.locateOnScreen(
            ruta_boton_img,
            region=region,
            confidence=confidence
        )
        if boton:
            pyautogui.click(pyautogui.center(boton))
            return
        time.sleep(0.3)

    raise RuntimeError(f"No se encontró el botón en pantalla: {ruta_boton_img}")
