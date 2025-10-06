import pyautogui
import pyperclip
import time
import webbrowser
from confi import COORDENADAS, PAUSA_GENERAL


def abrir_navegador():
    # Paso 1: Abrir Google en el navegador predeterminado
    webbrowser.open("https://www.google.com")
    time.sleep(1)  # Espera a que cargue Google

    # Paso 2: Click en la barra de búsqueda (Google)
    pyautogui.click(*COORDENADAS["campo_busqueda"])
    time.sleep(PAUSA_GENERAL)

    # Paso 3: Escribir el nombre del sistema o pegar el link
    pyperclip.copy("https://sfpya.edomexico.gob.mx/siigem/")  # Puedes cambiar esto cuando tengas el URL o nombre correcto
    pyautogui.hotkey("ctrl", "v")
    time.sleep(PAUSA_GENERAL)

    # Paso 4: Presionar Enter para acceder
    pyautogui.press("enter")
    time.sleep(2)  # Espera a que cargue la página

    # (Opcional) Paso 5: Hacer clic en el resultado correcto si es necesario
    # pyautogui.click(*COORDENADAS["entrar_google"])
    # time.sleep(5)

    print("🌐 Navegador abierto y página cargada")
    return True  # Devolvemos True para seguir con el flujo
