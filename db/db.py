import sqlite3
from datetime import datetime

DB_PATH = "archivos.db"

def conectar():
    return sqlite3.connect(DB_PATH)

def crear_tabla():
    with conectar() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS archivos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre_archivo TEXT UNIQUE,
                ruta_original TEXT,
                estado TEXT DEFAULT 'pendiente',
                fecha_subida TEXT,
                mensaje_error TEXT
            )
        ''')

def insertar_archivo(nombre_archivo, ruta_original):
    with conectar() as conn:
        try:
            conn.execute(
                "INSERT INTO archivos (nombre_archivo, ruta_original) VALUES (?, ?)",
                (nombre_archivo, ruta_original)
            )
            return True  # Se insertó
        except sqlite3.IntegrityError:
            return False  # Ya existía


def obtener_pendientes():
    with conectar() as conn:
        cursor = conn.execute(
            "SELECT nombre_archivo, ruta_original FROM archivos WHERE estado = 'pendiente'"
        )
        return cursor.fetchall()

def actualizar_estado(nombre_archivo, estado, mensaje_error=None):
    with conectar() as conn:
        conn.execute(
            '''UPDATE archivos
               SET estado = ?, fecha_subida = ?, mensaje_error = ?
               WHERE nombre_archivo = ?''',
            (estado, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), mensaje_error, nombre_archivo)
        )

def obtener_info(nombre_archivo):
    with conectar() as conn:
        cursor = conn.execute(
            "SELECT * FROM archivos WHERE nombre_archivo = ?",
            (nombre_archivo,)
        )
        return cursor.fetchone()
def reset_pendiente(nombre_archivo):
    """
    Marca un archivo como 'pendiente' nuevamente, limpiando fecha y mensaje de error.
    """
    with conectar() as conn:
        conn.execute(
            '''UPDATE archivos
               SET estado = 'pendiente', fecha_subida = NULL, mensaje_error = NULL
               WHERE nombre_archivo = ?''',
            (nombre_archivo,)
        )


def reset_todos_errores():
    """
    Marca todos los archivos con estado 'error' como 'pendiente', limpiando campos.
    """
    with conectar() as conn:
        conn.execute(
            '''UPDATE archivos
               SET estado = 'pendiente', fecha_subida = NULL, mensaje_error = NULL
               WHERE estado = 'error' '''
        )


def obtener_por_estado(estado):
    """
    Retorna lista de tuplas (nombre_archivo, ruta_original) por estado dado.
    """
    with conectar() as conn:
        cursor = conn.execute(
            "SELECT nombre_archivo, ruta_original FROM archivos WHERE estado = ?",
            (estado,)
        )
        return cursor.fetchall()
def eliminar_todos_los_registros():
    """
    Elimina todos los registros de la tabla 'archivos' sin borrar la base de datos.
    """
    with conectar() as conn:
        conn.execute("DELETE FROM archivos")
        print("✅ Todos los registros de la tabla 'archivos' han sido eliminados.")