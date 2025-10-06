import sqlite3

DB_PATH = "archivos.db"

def agregar_columna_estado_movido():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # 1) Renombrar la tabla antigua
    cursor.execute("ALTER TABLE archivos RENAME TO archivos_old;")
    
    # 2) Crear la nueva con la definición actualizada
    cursor.execute('''
        CREATE TABLE archivos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre_archivo TEXT UNIQUE,
            ruta_original TEXT,
            estado TEXT CHECK(estado IN ('pendiente','terminado','error','movido'))
                  DEFAULT 'pendiente',
            fecha_subida TEXT,
            mensaje_error TEXT
        );
    ''')
    
    # 3) Copiar datos de la vieja a la nueva (los registros anteriores seguirán su valor original)
    cursor.execute('''
        INSERT INTO archivos (id, nombre_archivo, ruta_original, estado, fecha_subida, mensaje_error)
        SELECT id, nombre_archivo, ruta_original, estado, fecha_subida, mensaje_error
        FROM archivos_old;
    ''')
    
    # 4) Borrar la tabla antigua
    cursor.execute("DROP TABLE archivos_old;")
    
    conn.commit()
    conn.close()
    print("✅ Migración completada: columna 'estado' ampliada con 'movido'.")
    
if __name__ == "__main__":
    agregar_columna_estado_movido()
