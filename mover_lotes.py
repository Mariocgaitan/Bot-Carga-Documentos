import os
import shutil
from db.db import obtener_por_estado, actualizar_estado
from confi import RUTA_TERMINADOS, RUTA_ERRORES
def mover_lote():
    """
    Mueve los archivos terminados a una subcarpeta "Terminados" dentro de su carpeta original.
    """
    # 1) Mover terminados a subcarpetas dentro de su ubicación original
    for nombre, ruta in obtener_por_estado("terminado"):
        # Obtener directorio original del archivo
        carpeta_original = os.path.dirname(ruta)
        nombre_archivo = os.path.basename(ruta)
        
        # Crear subcarpeta "Terminados" si no existe
        subcarpeta_terminados = os.path.join(carpeta_original, "Terminados")
        if not os.path.exists(subcarpeta_terminados):
            os.makedirs(subcarpeta_terminados)
        
        # Ruta del destino final
        destino = os.path.join(subcarpeta_terminados, nombre_archivo)
        
        # Mover el archivo
        try:
            shutil.move(ruta, destino)
            actualizar_estado(nombre, "movido")
            print(f"✔️ Movido a Terminados: {nombre} → {destino}")
        except Exception as e:
            print(f"❌ Error al mover {nombre}: {e}")

    # 2) Hacer lo mismo para errores
    for nombre, ruta in obtener_por_estado("error"):
        carpeta_original = os.path.dirname(ruta)
        nombre_archivo = os.path.basename(ruta)
        
        subcarpeta_errores = os.path.join(carpeta_original, "Errores")
        if not os.path.exists(subcarpeta_errores):
            os.makedirs(subcarpeta_errores)
        
        destino = os.path.join(subcarpeta_errores, nombre_archivo)
        
        try:
            shutil.move(ruta, destino)
            actualizar_estado(nombre, "movido")
            print(f"⚠️ Movido a Errores: {nombre} → {destino}")
        except Exception as e:
            print(f"❌ Error al mover {nombre}: {e}")

if __name__ == "__main__":
    mover_lote()
