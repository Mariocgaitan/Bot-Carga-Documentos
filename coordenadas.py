import pyautogui
import time

print("Presiona Ctrl+C para detener.")
try:
    while True:
        x, y = pyautogui.position()
        print(f"Posición: ({x}, {y})", end="\r")
        time.sleep(0.1)
except KeyboardInterrupt:
    print("\nPrograma terminado.")


