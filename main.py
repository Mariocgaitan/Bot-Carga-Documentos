import time
from bot.navegador import abrir_navegador
from bot.login import hacer_login
from bot.seleccion_pestaña import seleccionar_pestana
from bot.subir_archivo import subir_archivo

# Simula el driver, si luego usas Selenium puedes reemplazarlo
fake_driver = None

# Lista de archivos sin extensión (sin ".jpg")
archivos = ["WVU506088108420"]

def main():
    print("🚀 Iniciando bot RPA...")
    abrir_navegador()
    hacer_login(fake_driver)
    seleccionar_pestana()

    for nombre in archivos:
        subir_archivo(fake_driver, nombre)
        time.sleep(1) 

    print("✅ Proceso finalizado.")

if __name__ == "__main__":
    main()
