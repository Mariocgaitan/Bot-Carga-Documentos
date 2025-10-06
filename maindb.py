import time
import pyautogui
from confi import COORDENADAS
from db.scanner import escanear_directorio
from db.db import obtener_pendientes, actualizar_estado
from bot.navegador import abrir_navegador
from bot.login import hacer_login
from bot.seleccion_pestaña import seleccionar_pestana
from bot.subir_archivo import subir_archivo
from bot.terminar import escucha_tecla_salida
import threading
# === CONFIGURACIÓN ===
CARPETA_IMAGENES = r"C:\Users\mario\OneDrive\Documentos\archivos_Salomon" # Reemplaza con la ruta de tu carpeta de imágenes
HORAS_ESCANEO = 230
MAX_INTENTOS = 3

if __name__ == "__main__":
    # 1) Escanear nuevos archivos y validarlos por formato
    escanear_directorio(CARPETA_IMAGENES, horas=HORAS_ESCANEO)

    # 2) Obtener lista de pendientes
    pendientes = obtener_pendientes()
    if not pendientes:
        print("🚫 No hay archivos pendientes por procesar.")
        exit()

    # 3) Apertura de navegador y login
    # Lanza escucha de tecla en segundo plano
    threading.Thread(target=escucha_tecla_salida, daemon=True).start()
    driver = abrir_navegador()
    #hacer_login(driver)

    # 4) Seleccionar menú y pestañas
    #seleccionar_pestana()

    # 5) Procesar cada archivo con reintentos y verificación
    for nombre, ruta in pendientes:
        intento = 0
        exito = False
        while intento < MAX_INTENTOS and not exito:
            intento += 1
            try:
                print(f"🔄 Procesando {nombre} (intento {intento})")
                time.sleep(2)
                # Ejecuta hasta abrir vista previa
                nombre_archivo = subir_archivo(driver, nombre)
                
                # Pequeña espera para que UI muestre vista previa
                time.sleep(1)

                # Verificar presencia de preview y botón Terminar
                preview = pyautogui.locateOnScreen(
                    "assets/botones/campo_doc.png", confidence=0.4
                )
                btn_terminar = pyautogui.locateOnScreen(
                    "assets/botones/btn_terminar.png", confidence=0.6
                )

                if preview and btn_terminar:
                    # Click final en Terminar
                    pyautogui.click(*COORDENADAS["btn_terminar"])
                    time.sleep(3)
                    pyautogui.click(*COORDENADAS["continuar"])
                    time.sleep(1)

                    print(f"✅ {nombre} subido correctamente.")
                    actualizar_estado(nombre, "terminado")
                    exito = True
                else:
                    raise RuntimeError("No se detectó preview o botón Terminar.")

            except Exception as e:
                print(f"⚠️ Error en {nombre}: {e}")
                if intento < MAX_INTENTOS:
                    # Clic en Inicio y re-seleccionar pestañas
                    pyautogui.hotkey("ctrl", "shift", "tab") 
                    pyautogui.click(*COORDENADAS.get("btn_inicio", (955, 256)))
                    time.sleep(1)
                    seleccionar_pestana()
                else:
                    print(f"❌ Agotados {MAX_INTENTOS} intentos para {nombre}. Marcando error.")
                    actualizar_estado(nombre, "error", str(e))
                    pyautogui.hotkey("ctrl", "shift", "tab") 
                    pyautogui.click(*COORDENADAS.get("btn_inicio", (955, 256)))
                    time.sleep(.5)
                    seleccionar_pestana()

                    break

    print("✅ Proceso RPA completado.")
