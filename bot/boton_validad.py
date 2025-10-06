import time
import pyautogui

def click_checkbox_via_etiqueta(
    ruta_label_img: str,
    region: tuple = None,
    offset_x: int = -130,
    offset_y: int = 0,
    timeout: float = 10.0,
    confidence: float = 0.9
) -> None:
    """
    Localiza la etiqueta de texto junto a la casilla deseada dentro de una región acotada
    y hace clic en el checkbox desplazándose desde el centro de la etiqueta.

    :param ruta_label_img: Ruta al recorte de la imagen de la etiqueta (solo texto).
    :param region: Región (x, y, ancho, alto) donde buscar, para acelerar la detección.
    :param offset_x: Desplazamiento en píxeles en X desde el centro de la etiqueta (negativo = izquierda).
    :param offset_y: Desplazamiento en píxeles en Y desde el centro de la etiqueta.
    :param timeout: Cuántos segundos esperar antes de fallar.
    :param confidence: Nivel de confianza para locateOnScreen (0.0–1.0).
    """
    start = time.time()
    while time.time() - start < timeout:
        caja = pyautogui.locateOnScreen(
            ruta_label_img,
            region=region,
            confidence=confidence
        )
        if caja:
            # Centro de la etiqueta
            cx, cy = pyautogui.center(caja)
            # Calcula posición del checkbox
            tx = cx + offset_x
            ty = cy + offset_y
            pyautogui.click(tx, ty)
            return
        time.sleep(0.3)

    raise RuntimeError(f"No se encontró la etiqueta en pantalla: {ruta_label_img}")

if __name__ == "__main__":
    # Ejemplo de uso:
    ruta_etiqueta = "assets/botones/btn_validar.png"
    # Definimos la región aproximada donde aparece la etiqueta: (x, y, ancho, alto)
    REGION_ETIQUETA = (500, 600, 700, 800)  # ajusta según tu ventana

    try:
        click_checkbox_via_etiqueta(
            ruta_label_img=ruta_etiqueta,
            region=REGION_ETIQUETA,
            offset_x=-40,   # Ajusta para que el clic caiga justo en la casilla
            offset_y=0,
            timeout=8,
            confidence=0.85
        )
        print("✅ Casilla marcada correctamente.")
    except RuntimeError as err:
        print(f"❌ Error: {err}")

