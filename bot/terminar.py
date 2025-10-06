import keyboard
import threading
import os

def escucha_tecla_salida():
    print("🔴 Presiona 'ESC' para detener el programa de forma segura.")
    keyboard.wait('esc')
    print("\n🚪 Finalizando programa...")
    os._exit(0)