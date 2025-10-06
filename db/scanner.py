import os
import time
from db.db import insertar_archivo, crear_tabla, actualizar_estado
import re


def escanear_directorio(base_dir, horas=24):
    """
    Escanea recursivamente base_dir, y registra archivos .jpg
    que hayan sido modificados en las últimas 'horas' horas.
    Si el nombre no cumple el patrón (3 letras + 12 dígitos = 15 char), se marca como error.
    """
    ahora = time.time()
    limite_tiempo = ahora - (horas * 3600)

    nuevos = 0
    errores = 0
    existentes = 0

    # Definir patrón: 3 letras seguidas de 12 dígitos
    patron = re.compile(r'^[A-Za-z]{3}\d{12}$')

    for carpeta_actual, _, archivos in os.walk(base_dir):
        for archivo in archivos:
            print(f"📂 Archivo encontrado: {archivo}") 
            if archivo.lower().endswith(".png"):
                ruta_completa = os.path.join(carpeta_actual, archivo)
                #print(f"📂 Ruta completa: {ruta_completa}")  # Agrega esta línea
                # Verifica tiempo de modificación
                if os.path.getmtime(ruta_completa) < limite_tiempo:
                    continue

                nombre_sin_ext = os.path.splitext(archivo)[0]
                # Inserta registro básico
                if insertar_archivo(nombre_sin_ext, ruta_completa):
                    # Validación de formato
                    if not patron.match(nombre_sin_ext):
                        actualizar_estado(nombre_sin_ext, 'error', 'Formato inválido')
                        print(f"❌ Formato inválido: {nombre_sin_ext}")
                        errores += 1
                    else:
                        print(f"🗂️ Agregado como pendiente: {nombre_sin_ext}")
                        nuevos += 1
                else:
                    existentes += 1  # Opcional, si quieres llevar la cuenta de los ya existentes

    print(f"\n✅ Escaneo completo. {nuevos} nuevos pendientes, {errores} errores formateo.")
