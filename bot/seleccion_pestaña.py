import pyautogui
import time
from confi import COORDENADAS, PAUSA_GENERAL


def seleccionar_pestana():
    # Paso 1: Hacer clic en el menú principal
    time.sleep(1)
    pyautogui.click(*COORDENADAS["menu_principal"])
    time.sleep(PAUSA_GENERAL)

    # Paso 2: Hacer clic en la pestaña deseada
    pyautogui.click(*COORDENADAS["pestana"])
    time.sleep(PAUSA_GENERAL)

    # Paso 3: Hacer clic en la subpestaña
    pyautogui.click(*COORDENADAS["subpestana"])
    time.sleep(PAUSA_GENERAL)
    # Paso 4: Hacer clic en Parcial
    pyautogui.click(*COORDENADAS["parcial"], button = "right")
    time.sleep(.5)
    #LLegar a la ventana adecuada

    print("📂 Pestaña y subpestaña seleccionadas")
