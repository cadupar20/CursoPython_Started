import sqlite3
import re
import os
from datetime import datetime


def inicializar_bd(db_path="palabras.db"):
    """
    Crea las tablas necesarias en la base de datos si no existen.
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Tabla de archivos procesados
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS archivos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre_archivo TEXT NOT NULL UNIQUE,
            ruta_completa TEXT,
            fecha_procesado TEXT NOT NULL
        )
    """)

    # Tabla de palabras con referencia al archivo
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS palabras (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            archivo_id INTEGER NOT NULL,
            palabra TEXT NOT NULL,
            cantidad INTEGER NOT NULL DEFAULT 0,
            FOREIGN KEY (archivo_id) REFERENCES archivos(id) ON DELETE CASCADE
        )
    """)

    conn.commit()
    conn.close()


def archivo_ya_procesado(nombre_archivo, db_path="palabras.db"):
    """
    Verifica si un archivo ya fue procesado anteriormente.
    
    Returns:
        tuple or None: (id, nombre_archivo, ruta_completa, fecha_procesado) si existe, None si no.
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, nombre_archivo, ruta_completa, fecha_procesado
        FROM archivos WHERE nombre_archivo = ?
    """, (nombre_archivo,))
    resultado = cursor.fetchone()
    conn.close()
    return resultado


def eliminar_datos_archivo(archivo_id, db_path="palabras.db"):
    """
    Elimina todas las palabras asociadas a un archivo y el registro del archivo,
    a fin de evitar duplicidad de archivos de texto procesados y por ende duplicidad 
    de palabras
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    # Eliminar palabras asociadas
    cursor.execute("DELETE FROM palabras WHERE archivo_id = ?", (archivo_id,))
    # Eliminar el registro del archivo
    cursor.execute("DELETE FROM archivos WHERE id = ?", (archivo_id,))
    conn.commit()
    conn.close()


def leer_archivo_y_contar_palabras(ruta_archivo, db_path="palabras.db", forzar_reejecutar=False):
    """
    Lee un archivo de texto, cuenta las palabras y almacena los resultados
    en una base de datos SQLite, asociando cada palabra al archivo procesado.
    
    Si el archivo ya fue procesado antes, pregunta al usuario si desea borrar
    los datos anteriores y reprocesarlo.

    Args:
        ruta_archivo (str): Ruta al archivo de texto a procesar.
        db_path (str): Ruta donde se creará/actualizará la base de datos.
        forzar_reejecutar (bool): Si True, no pregunta y reemplaza los datos.
    
    Returns:
        dict: Diccionario con {palabra: cantidad} de todas las palabras encontradas.
    """
    # --- Validar que el archivo existe ---
    if not os.path.exists(ruta_archivo):
        raise FileNotFoundError(f"El archivo '{ruta_archivo}' no existe.")

    nombre_archivo = os.path.basename(ruta_archivo)
    ruta_completa = os.path.abspath(ruta_archivo)

    # --- Inicializar BD si es necesario ---
    inicializar_bd(db_path)

    # --- Verificar si ya fue procesado ---
    registro = archivo_ya_procesado(nombre_archivo, db_path)
    if registro is not None:
        archivo_id, _, _, fecha_anterior = registro
        print(f"\n⚠️  El archivo '{nombre_archivo}' ya fue procesado el {fecha_anterior}.")
        
        if not forzar_reejecutar:
            respuesta = input("¿Desea eliminar los datos anteriores y reprocesarlo? (s/N): ").strip().lower()
            if respuesta != 's' and respuesta != 'si' and respuesta != 'sí' and respuesta != 'y' and respuesta != 'yes':
                print("❌ Operación cancelada por el usuario.")
                return None
        else:
            print("→ Forzando re-ejecución: se eliminarán los datos anteriores.")
        
        # Eliminar datos anteriores
        eliminar_datos_archivo(archivo_id, db_path)
        print(f"🗑️  Datos anteriores de '{nombre_archivo}' eliminados.")
    
    # --- 1. Leer el contenido del archivo ---
    with open(ruta_archivo, "r", encoding="utf-8") as f:
        contenido = f.read()

    # --- 2. Extraer todas las palabras (solo letras, sin puntuación) ---
    # Genera una lista "palabras" con todas las palabras encontradas en base a la expresión regular
    # del archivo "contenido" mediante la función re.findall y en minusculas
    palabras = re.findall(r"[a-zA-ZáéíóúüñÁÉÍÓÚÜÑ]+", contenido.lower())

    # --- 3. Agrupar palabras iguales y contar ---
    # Genera un diccionario "conteo" con las palabras y su cantidad
    # El método `.get(clave, valor_por_defecto)` busca una clave en el diccionario:
    # - Si la __clave existe__: devuelve su valor actual
    # - Si la __clave NO existe__: devuelve el valor por defecto (en este caso `0`)

    conteo = {} #diccionario
    for palabra in palabras:
        conteo[palabra] = conteo.get(palabra, 0) + 1 

    # --- 4. Almacenar en base de datos SQLite ---
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Insertar registro del archivo
    fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("""
        INSERT INTO archivos (nombre_archivo, ruta_completa, fecha_procesado)
        VALUES (?, ?, ?)
    """, (nombre_archivo, ruta_completa, fecha_actual))
    archivo_id = cursor.lastrowid

    # Insertar cada palabra asociada al archivo
    for palabra, cantidad in conteo.items():
        cursor.execute("""
            INSERT INTO palabras (archivo_id, palabra, cantidad)
            VALUES (?, ?, ?)
        """, (archivo_id, palabra, cantidad))

    conn.commit()
    conn.close()

    print(f"\n✅ Archivo: '{nombre_archivo}'")
    print(f"   Procesadas {len(palabras)} palabras en total.")
    print(f"   {len(conteo)} palabras únicas encontradas.")
    print(f"   Datos guardados en la base de datos: '{db_path}'")

    return conteo


def consultar_archivos_procesados(db_path="palabras.db"):
    """
    Muestra todos los archivos que han sido procesados.
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT a.id, a.nombre_archivo, a.ruta_completa, a.fecha_procesado,
               COUNT(p.id) as total_palabras,
               SUM(p.cantidad) as total_ocurrencias
        FROM archivos a
        LEFT JOIN palabras p ON p.archivo_id = a.id
        GROUP BY a.id
        ORDER BY a.fecha_procesado DESC
    """)
    resultados = cursor.fetchall()
    conn.close()

    if not resultados:
        print("\n📂 No hay archivos procesados todavía.")
        return []

    print(f"\n{'ID':<4} {'Archivo':<25} {'Palabras Únicas':<16} {'Total Ocurrencias':<18} {'Fecha':<20}")
    print("-" * 85)
    for archivo_id, nombre, ruta, fecha, total_palabras, total_ocurrencias in resultados:
        total_palabras = total_palabras or 0
        total_ocurrencias = total_ocurrencias or 0
        print(f"{archivo_id:<4} {nombre:<25} {total_palabras:<16} {total_ocurrencias:<18} {fecha:<20}")

    return resultados


def consultar_palabras_por_archivo(archivo_id=None, nombre_archivo=None, db_path="palabras.db",
                                    ordenar_por="cantidad", limite=50):
    """
    Consulta las palabras de un archivo específico, mostrando sus cantidades.

    Args:
        archivo_id (int): ID del archivo en la BD.
        nombre_archivo (str): Nombre del archivo (alternativa al ID).
        db_path (str): Ruta a la base de datos.
        ordenar_por (str): 'cantidad' o 'palabra'.
        limite (int): Máximo de resultados.
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    if nombre_archivo and not archivo_id:
        cursor.execute("SELECT id FROM archivos WHERE nombre_archivo = ?", (nombre_archivo,))
        row = cursor.fetchone()
        if not row:
            print(f"❌ No se encontró el archivo '{nombre_archivo}' en la base de datos.")
            conn.close()
            return []
        archivo_id = row[0]

    if not archivo_id:
        print("❌ Debe proporcionar un archivo_id o nombre_archivo.")
        conn.close()
        return []

    order_clause = "cantidad DESC" if ordenar_por == "cantidad" else "palabra ASC"

    cursor.execute(f"""
        SELECT p.palabra, p.cantidad
        FROM palabras p
        WHERE p.archivo_id = ?
        ORDER BY {order_clause}
        LIMIT ?
    """, (archivo_id, limite))

    resultados = cursor.fetchall()

    cursor.execute("SELECT nombre_archivo FROM archivos WHERE id = ?", (archivo_id,))
    nombre = cursor.fetchone()[0]
    
    conn.close()

    if not resultados:
        print(f"\n📭 El archivo '{nombre}' no tiene palabras registradas.")
        return []

    print(f"\n📄 Palabras del archivo: '{nombre}' (ID: {archivo_id})")
    total_palabras = sum(c for _, c in resultados)
    print(f"{'Palabra':<20} {'Cantidad':<10}")
    print("-" * 30)
    for palabra, cantidad in resultados:
        print(f"{palabra:<20} {cantidad:<10}")
    print(f"\nTotal de ocurrencias mostradas: {total_palabras}")

    return resultados


def consultar_estadisticas_globales(db_path="palabras.db"):
    """
    Muestra estadísticas globales de todas las palabras en la base de datos.
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM archivos")
    total_archivos = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(DISTINCT palabra) FROM palabras")
    total_palabras_unicas = cursor.fetchone()[0]

    cursor.execute("SELECT SUM(cantidad) FROM palabras")
    total_ocurrencias = cursor.fetchone()[0] or 0

    cursor.execute("""
        SELECT p.palabra, SUM(p.cantidad) as total
        FROM palabras p
        GROUP BY p.palabra
        ORDER BY total DESC
        LIMIT 10
    """)
    top_palabras = cursor.fetchall()

    conn.close()

    print("\n📊 ESTADÍSTICAS GLOBALES")
    print("=" * 40)
    print(f"📁 Archivos procesados:     {total_archivos}")
    print(f"🔤 Palabras únicas totales: {total_palabras_unicas}")
    print(f"📝 Total de ocurrencias:    {total_ocurrencias}")
    
    if top_palabras:
        print(f"\n🏆 Top 10 palabras más frecuentes:")
        print(f"{'Palabra':<20} {'Total':<10}")
        print("-" * 30)
        for palabra, total in top_palabras:
            print(f"{palabra:<20} {total:<10}")


def buscar_palabra_en_bd(palabra_buscar, nombre_archivo=None, db_path="palabras.db"):
    """
    Busca una palabra en la base de datos, opcionalmente filtrada por archivo.
    Solo consulta la BD, no procesa archivos de texto.
    
    Args:
        palabra_buscar (str): Palabra a buscar.
        nombre_archivo (str, optional): Si se especifica, busca solo en ese archivo.
        db_path (str): Ruta a la base de datos.
    
    Returns:
        tuple: (cantidad_en_archivo, nombre_archivo_encontrado)
        donde cantidad es 0 si no se encuentra.
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    if nombre_archivo:
        # Buscar la palabra en un archivo específico
        cursor.execute("""
            SELECT p.cantidad
            FROM palabras p
            JOIN archivos a ON a.id = p.archivo_id
            WHERE p.palabra = ? AND a.nombre_archivo = ?
        """, (palabra_buscar.lower(), nombre_archivo))
    else:
        # Buscar globalmente (todas las ocurrencias)
        cursor.execute("""
            SELECT SUM(p.cantidad)
            FROM palabras p
            WHERE p.palabra = ?
        """, (palabra_buscar.lower(),))
    
    resultado = cursor.fetchone()
    cantidad = resultado[0] if resultado and resultado[0] else 0
    
    conn.close()
    return cantidad


def generar_reporte_busqueda(palabra_buscar, nombre_archivo, cantidad, db_path):
    """Genera el texto del reporte de búsqueda para guardar en archivo."""
    from datetime import datetime
    
    lineas = []
    lineas.append("=" * 50)
    lineas.append("RESULTADO DE BÚSQUEDA")
    lineas.append("=" * 50)
    lineas.append(f"Archivo:         \"{nombre_archivo}\"")
    lineas.append(f"Palabra buscada: \"{palabra_buscar}\"")
    lineas.append(f"Base de datos:   {db_path}")
    lineas.append("-" * 50)
    
    if cantidad == 0:
        lineas.append(f"❌ La palabra \"{palabra_buscar}\" no aparece en \"{nombre_archivo}\".")
    else:
        lineas.append(f"✅ La palabra \"{palabra_buscar}\" aparece {cantidad} vez/veces")
        lineas.append(f"   en el archivo \"{nombre_archivo}\".")
    
    lineas.append("")
    lineas.append("=" * 50)
    lineas.append(f"Generado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lineas.append("=" * 50)
    
    return "\n".join(lineas)


# --- EJEMPLO DE USO ---
if __name__ == "__main__":
    import sys
    import argparse

    parser = argparse.ArgumentParser(
        description="Procesador de archivos de texto - Cuenta palabras y almacena en BD."
    )
    parser.add_argument("archivo", nargs="?", default=None,
                        help="Archivo de texto a procesar (nuevo)")
    parser.add_argument("--buscar", "-b", default=None,
                        help="Buscar una palabra en la BD (solo consulta, no procesa)")
    parser.add_argument("--output", "-o", default=None,
                        help="Guardar resultado de búsqueda en un archivo de texto")
    parser.add_argument("--force", action="store_true",
                        help="Forzar re-procesamiento sin preguntar")
    parser.add_argument("--db", "-d", default="palabras.db",
                        help="Ruta a la base de datos (por defecto: palabras.db)")

    args = parser.parse_args()

    # Validar que se especifico al menos un modo
    if not args.archivo and not args.buscar:
        print("")
        print("=" * 60)
        print("  WORD COUNTER - Procesador de archivos de texto")
        print("=" * 60)
        print("")
        print("  Debe especificar un archivo a procesar o una palabra a buscar.")
        print("")
        print("  EJEMPLOS DE USO:")
        print("  ---------------")
        print("")
        print("  1) Procesar un archivo de texto y contar sus palabras:")
        print('     python word_counter.py evangelio_san_marcos.txt')
        print("")
        print("  2) Buscar una palabra en un archivo ya procesado:")
        print('     python word_counter.py evangelio_san_marcos.txt --buscar "Jesus"')
        print("")
        print("  3) Buscar una palabra y guardar el resultado en un archivo:")
        print('     python word_counter.py evangelio_san_marcos.txt -b "Jesus" -o resultado.txt')
        print("")
        print("  4) Forzar re-procesamiento de un archivo ya procesado:")
        print('     python word_counter.py evangelio_san_marcos.txt --force')
        print("")
        print("  Ayuda completa con:  python word_counter.py --help")
        print("")
        sys.exit(1)

    # Inicializar base de datos
    inicializar_bd(args.db)

    # Validar que la BD existe para búsqueda
    if args.buscar and not os.path.exists(args.db):
        print(f"❌ Error: La base de datos '{args.db}' no existe.")
        print("   Primero debes procesar un archivo con: python word_counter.py <archivo.txt>")
        sys.exit(1)

    # Modo búsqueda por archivo (solo consulta BD, no procesa archivos):
    #   python word_counter.py ejemplo.txt --buscar "hola"
    #   python word_counter.py ejemplo.txt --buscar "hola" --output resultado.txt
    if args.buscar:
        nombre_archivo = os.path.basename(args.archivo)

        # Validar que el archivo existe en la base de datos
        conn = sqlite3.connect(args.db)
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM archivos WHERE nombre_archivo = ?", (nombre_archivo,))
        archivo_existe = cursor.fetchone()[0] > 0
        conn.close()

        if not archivo_existe:
            print(f"\n[ERROR] ❌ El archivo \"{nombre_archivo}\" no esta registrado en la base de datos.")
            print(f"   Primero debes procesarlo con: python word_counter.py {nombre_archivo}")
            sys.exit(1)

        cantidad = buscar_palabra_en_bd(args.buscar, nombre_archivo, args.db)

        if args.output:
            reporte = generar_reporte_busqueda(args.buscar, nombre_archivo, cantidad, args.db)
            with open(args.output, "w", encoding="utf-8") as f:
                f.write(reporte)
            print(f"✅ Resultado guardado en: '{args.output}'")
        else:
            if cantidad > 0:
                print(f"\n🔍 La palabra \"{args.buscar}\" aparece {cantidad} vez/veces en \"{nombre_archivo}\".")
            else:
                print(f"\n❌ La palabra \"{args.buscar}\" no aparece en \"{nombre_archivo}\".")
        sys.exit(0)

    # Modo normal: procesar archivo
    #   python word_counter.py ejemplo.txt
    #   python word_counter.py ejemplo.txt --force
    if args.archivo:
        # Validar que el archivo de texto existe en la ruta especificada
        if not os.path.exists(args.archivo):
            print(f"\n[ERROR] Archivo inexistente: \"{args.archivo}\"")
            print("         Verifique la ruta donde se encuentra el archivo de texto.")
            sys.exit(1)

        resultado = leer_archivo_y_contar_palabras(args.archivo, args.db, forzar_reejecutar=args.force)
        if resultado:
            nombre = os.path.basename(args.archivo)
            consultar_palabras_por_archivo(nombre_archivo=nombre, db_path=args.db, limite=20)
            consultar_archivos_procesados(args.db)
            consultar_estadisticas_globales(args.db)
