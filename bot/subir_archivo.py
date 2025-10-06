import pyautogui
import pyperclip
import time
import os
from confi import COORDENADAS, PAUSA_GENERAL, RUTA_ARCHIVOS
from bot.boton_validad import click_checkbox_via_etiqueta
from bot.boton_continuar import click_boton_via_imagen  
from db.db import actualizar_estado

def subir_archivo(driver, nombre_sin_extension):
    nombre_archivo = f"{nombre_sin_extension}.png"
    ruta_etiqueta = "assets/botones/casilla_validar.png"
    REGION_ETIQUETA = (200, 200, 900, 900)
    ruta_boton_azul = "assets/botones/btn_azul.png"
    ruta_imagen_listo = "assets/botones/campo_repetido.png"  # Ruta de la imagen que indica que la carga está lista

    # Paso 1: Click en campo para ingresar nombre de archivo
    pyautogui.click(*COORDENADAS["campo_nombre_archivo"])
    pyautogui.hotkey("ctrl", "a")  # Selecciona todo el texto
    pyautogui.press("backspace") 
    time.sleep(1)

    # Paso 2: Escribir nombre sin extensión (ej. IMG001)
    pyperclip.copy(nombre_sin_extension)
    pyautogui.hotkey("ctrl", "v")
    time.sleep(.8)

    # Paso 3: Click en botón "Buscar"
    pyautogui.click(*COORDENADAS["btn_buscar"])
    time.sleep(.5)

    # Verificar si aparece la imagen "listo"
    try:
        print("🔍 Verificando si ya está marcado como listo...")
        imagen_listo = pyautogui.locateOnScreen(ruta_imagen_listo, confidence=0.85)
        if imagen_listo:
            print(f"✅ Imagen 'listo' detectada. Marcando {nombre_sin_extension} como terminado.")
            actualizar_estado(nombre_sin_extension, "terminado")
            return "YA_TERMINADO"  # Indicamos que ya estaba marcado como terminado
        print("⏭️ No está marcado como listo, continuando...")
    except Exception:
        print("⏭️ Verificación de 'listo' omitida, continuando...")
        pass

    # Verificar si aparece el botón "Azul" (OPCIONAL)
    try:
        print("🔍 Verificando si aparece botón azul...")
        boton_azul = pyautogui.locateOnScreen(ruta_boton_azul, confidence=0.80)
        if boton_azul:
            print("🔵 Botón 'Azul' detectado. Repitiendo el proceso.")
            pyautogui.click(pyautogui.center(boton_azul))
            time.sleep(1)
            return subir_archivo(driver, nombre_sin_extension)
        print("⏭️ No hay botón azul, continuando...")
    except Exception:
        print("⏭️ Verificación de botón azul omitida, continuando...")
        pass
    print("Buscando botón 'Validar'...")
    try:
        click_checkbox_via_etiqueta(
            ruta_label_img=ruta_etiqueta,
            region=REGION_ETIQUETA,
            offset_x=-130,
            offset_y=0,
            timeout=8,
            confidence=0.60
        )
        print("✅ Botón 'Validar' detectado y marcado.")
    except RuntimeError as e:
        print(f"❌ Error: {e}")
        raise RuntimeError("Botón 'Validar' no encontrado.")


    time.sleep(.5)

    # Paso 5: Click en botón "Continuar"
    click_boton_via_imagen("assets/botones/btn_continuar.png", region=(500, 500, 1000, 1000))

    time.sleep(2)

    # Paso 6: Click en botón "Subir"
    pyautogui.click(*COORDENADAS["btn_subir"])
    time.sleep(1)  # Espera a que se abra el explorador de archivos

    # Paso 7: Click en campo del explorador para escribir nombre del archivo
    pyautogui.click(*COORDENADAS["campo_subir_archivo"])
    time.sleep(2)

    # Paso 8: Escribir nombre + .jpg en el explorador (sin ruta completa)
    pyperclip.copy(nombre_archivo)
    pyautogui.hotkey("ctrl", "v")
    time.sleep(PAUSA_GENERAL)

    # Paso 9: Click en "Abrir"
    pyautogui.click(*COORDENADAS["btn_abrir"])
    time.sleep(1)
    # Nota: El clic final en "Terminar" se debe hacer después de verificar
    print(f"🔄 Listo para validar carga de: {nombre_archivo}")
    return nombre_archivo