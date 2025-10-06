import pyautogui
import pyperclip
import time
import sys
from confi import COORDENADAS, USUARIO, PASSWORD, PAUSA_GENERAL
def wait_for_element(image_path, timeout=30):
    """Espera hasta que la imagen aparezca o supera el timeout."""
    t0 = time.time()
    while time.time() - t0 < timeout:
        try:
            if pyautogui.locateOnScreen(image_path, confidence=0.6):
                return True
        except pyautogui.ImageNotFoundException:
            pass  # Ignora y sigue esperando
        time.sleep(1)
    return False
def hacer_login(driver=None):
    # 1) Esperamos a que el campo de usuario esté visible
    if not wait_for_element("assets/botones/campo_usuario.png", timeout=60):
        print("❌ No se encontró el campo de usuario después de esperar. Cerrando el programa.")
        sys.exit(1)  

    # Paso 1: Click en el campo de usuario
    pyautogui.click(*COORDENADAS["campo_usuario"])
    time.sleep(PAUSA_GENERAL)

    # Paso 2: Escribir o pegar usuario
    pyperclip.copy(USUARIO)
    pyautogui.hotkey("ctrl", "v")
    time.sleep(PAUSA_GENERAL)

    # Paso 3: Click en el campo de contraseña
    pyautogui.click(*COORDENADAS["campo_password"])
    time.sleep(PAUSA_GENERAL)

    # Paso 4: Escribir o pegar contraseña
    pyperclip.copy(PASSWORD)
    pyautogui.hotkey("ctrl", "v")
    time.sleep(PAUSA_GENERAL)
    #Autenticar paso 5
    #pyautogui.click(*COORDENADAS["btn_autenticar"])
    #time.sleep(PAUSA_GENERAL) 

    # Paso 5: Click en botón de login (o autenticar)
    pyautogui.click(*COORDENADAS["btn_login"])
    time.sleep(2)  # Espera a que cargue el sistema

    print("🔐 Login realizado con éxito")
