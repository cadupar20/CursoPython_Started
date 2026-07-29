# CursoPython_Started

Repositorio con scripts en Python para aprender conceptos fundamentales: **procesamiento de archivos de texto con SQLite** y **manipulación de arrays con NumPy**.

---

## 📋 Requisitos comunes

- **Python 3.6+**
- **NumPy** (para la sección de arrays)

## 🚀 Instalación

1. Cloná el repositorio (o descargá los archivos) en tu computadora:
   ```bash
   git clone <url-del-repositorio>
   cd CursoPython_Started
   ```

2. Creá un entorno virtual de Python:
   ```bash
   python -m venv venv
   ```

3. Activá el entorno virtual:

   En **Windows (cmd)**:
   ```bash
   venv\Scripts\activate
   ```

   En **Windows (PowerShell)**:
   ```powershell
   venv\Scripts\Activate.ps1
   ```

   En **Linux / macOS**:
   ```bash
   source venv/bin/activate
   ```

4. Instalá las dependencias necesarias:
   ```bash
   pip install numpy
   ```

5. Verificá que todo funcione:

   ```bash
   python word_counter.py ejemplo.txt
   python array_python.py
   ```

> ⚠️ **Importante:** Cada vez que reiniciés la terminal o la sesión, **debes volver a activar el entorno virtual** (paso 3) antes de ejecutar cualquier comando con Python. Mientras el entorno esté activo verás `(venv)` al inicio del prompt.

---

# 📖 1. Contador de Palabras en Archivos de Texto (`word_counter.py`)

Script en Python que lee archivos de texto, cuenta las palabras y almacena los resultados en una base de datos SQLite, asociando cada palabra al archivo del que proviene.

## Uso Básico

### Opción 1: Procesar un archivo nuevo

```bash
python word_counter.py tu_archivo.txt
```

El script procesará `tu_archivo.txt`, contará todas sus palabras y las guardará en `palabras.db`.

### Opción 2: Forzar reprocesamiento sin preguntar

```bash
python word_counter.py tu_archivo.txt --force
```

Si el archivo ya fue procesado antes, con `--force` se omitirá la pregunta de confirmación y se reprocesará automáticamente.

---

## 🔍 Buscar una palabra (solo consulta en BD, no procesa archivos)

Una vez que hayas procesado uno o más archivos, puedes buscar cuántas veces aparece una palabra específica en un archivo determinado **sin tener que volver a procesar el archivo de texto**. La consulta se realiza directamente sobre la base de datos SQLite.

### Buscar y mostrar en pantalla

```bash
python word_counter.py ejemplo.txt --buscar "hola"
```

Salida esperada:
```
🔍 La palabra "hola" aparece 5 vez/veces en "ejemplo.txt".
```

### Buscar y guardar resultado en un archivo de texto

```bash
python word_counter.py ejemplo.txt --buscar "hola" --output resultado.txt
```

Salida esperada:
```
✅ Resultado guardado en: 'resultado.txt'
```

El archivo `resultado.txt` contendrá:
```
RESULTADO DE BÚSQUEDA
Archivo:         "ejemplo.txt"
Palabra buscada: "hola"
Base de datos:   palabras.db
--------------------------------------------------
✅ La palabra "hola" aparece 5 vez/veces
   en el archivo "ejemplo.txt".

Generado: 2026-07-06 09:37:07
```

### Buscar una palabra que no existe

```bash
python word_counter.py ejemplo.txt --buscar "palabraquenoexiste"
```

Salida esperada:
```
❌ La palabra "palabraquenoexiste" no aparece en "ejemplo.txt".
```

## 🧠 Funciones Disponibles (para usar desde Python)

Puedes importar el script desde otro código Python:

```python
from word_counter import (
    leer_archivo_y_contar_palabras,
    consultar_palabras_por_archivo,
    consultar_archivos_procesados,
    consultar_estadisticas_globales,
    inicializar_bd
)

# 1. Procesar un archivo
resultado = leer_archivo_y_contar_palabras("mi_archivo.txt")
# resultado es un dict: {"palabra": cantidad, ...}

# 2. Ver palabras de un archivo específico
consultar_palabras_por_archivo(nombre_archivo="mi_archivo.txt", limite=20)

# 3. Listar todos los archivos procesados
consultar_archivos_procesados()

# 4. Ver estadísticas globales
consultar_estadisticas_globales()
```

## 🗄️ Estructura de la Base de Datos

La base de datos `palabras.db` contiene dos tablas:

### Tabla `archivos`
| Columna | Tipo | Descripción |
|---------|------|-------------|
| id | INTEGER | Identificador único del archivo |
| nombre_archivo | TEXT | Nombre del archivo procesado (único) |
| ruta_completa | TEXT | Ruta completa del archivo |
| fecha_procesado | TEXT | Fecha y hora del procesamiento |

### Tabla `palabras`
| Columna | Tipo | Descripción |
|---------|------|-------------|
| id | INTEGER | Identificador único |
| archivo_id | INTEGER | ID del archivo al que pertenece la palabra |
| palabra | TEXT | La palabra en minúsculas |
| cantidad | INTEGER | Número de veces que aparece la palabra en el archivo |

## 🔄 Reprocesamiento de Archivos

Cuando ejecutas el script con un archivo que **ya fue procesado anteriormente** (mismo nombre), el sistema:

1. Detecta que el archivo ya existe en la base de datos.
2. Muestra un mensaje indicando cuándo fue procesado por última vez.
3. **Pregunta al usuario** si desea eliminar los datos anteriores y reprocesar.
4. Si respondes `s` / `si` / `y`, se eliminan los datos viejos y se procesa de nuevo.
5. Si respondes cualquier otra cosa, la operación se cancela.

Esto permite tener siempre datos actualizados sin perder información accidentalmente.

## ✨ Características

- ✅ **Cuenta palabras** ignorando mayúsculas/minúsculas (todo se guarda en minúsculas).
- ✅ **Soporta caracteres especiales** del español: tildes (áéíóú), ñ, ü.
- ✅ **Ignora puntuación**: comas, puntos, signos, etc. no se consideran parte de las palabras.
- ✅ **Asocia cada palabra al archivo** del que proviene.
- ✅ **Lleva registro de archivos procesados** con fecha y hora.
- ✅ **Pregunta antes de reprocesar** un archivo ya existente.
- ✅ **Estadísticas globales**: palabras más frecuentes, total de archivos, etc.
- ✅ **No requiere instalar nada** externo a Python.

## 🧪 Ejemplo de Uso

```bash
# Procesar un archivo
python word_counter.py mi_libro.txt

# Salida esperada:
# ✅ Archivo: 'mi_libro.txt'
#    Procesadas 15000 palabras en total.
#    2500 palabras únicas encontradas.
#    Datos guardados en la base de datos: 'palabras.db'
```

## 📁 Archivos Generados

| Archivo | Descripción |
|---------|-------------|
| `word_counter.py` | Script principal |
| `palabras.db` | Base de datos SQLite con los resultados |
| `ejemplo.txt` | Archivo de ejemplo (solo si se ejecuta sin argumentos) |

## 📝 Notas

- La base de datos `palabras.db` se crea automáticamente en la misma carpeta del script.
- Si la base de datos ya existe, los datos se agregan sin perder la información previa (nuevos archivos se suman, archivos repetidos se actualizan con confirmación).
- Para empezar desde cero, simplemente borra el archivo `palabras.db`.

---

# 📐 2. Arrays en Python con NumPy (`array_python.py`)

El archivo `array_python.py` contiene ejemplos prácticos para aprender a trabajar con **arrays multidimensionales** en Python, primero con listas anidadas nativas y luego con la librería **NumPy**.

## 🔹 Arrays 3D con listas nativas de Python

Muestra cómo crear un array tridimensional (2×3×4) usando listas anidadas sin librerías externas:

```python
my_3d_array = [
    [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]],
    [[13, 14, 15, 16], [17, 18, 19, 20], [21, 22, 23, 24]]
]
print(my_3d_array[0][1][2])  # Output: 7
```

## 🔹 Arrays 3D con NumPy (`numpy.array`)

Crea la misma estructura pero con NumPy, permitiendo una sintaxis más compacta y funcionalidades avanzadas:

```python
import numpy as np

mi_3d_array = np.array([
    [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]],
    [[13, 14, 15, 16], [17, 18, 19, 20], [21, 22, 23, 24]]
])

print(mi_3d_array[0][1][2])    # Output: 7
print(mi_3d_array[0, 1, 2])    # Output: 7 (sintaxis alternativa)
```

## 🔹 Conceptos que cubre `array_python.py`

| Concepto | Ejemplo | Descripción |
|----------|---------|-------------|
| **Creación de arrays** | `np.array([...])` | Arrays 1D, 2D y 3D desde listas de Python |
| **Acceso a elementos** | `arr[0, 1, 2]` | Acceso por coordenadas en múltiples dimensiones |
| **Índices negativos** | `arr[1, -1]` | Acceso desde el final del array |
| **Dimensiones** | `arr.ndim` | Consultar el número de dimensiones de un array |
| **Crear con `ndmin`** | `np.array([...], ndmin=5)` | Forzar un número específico de dimensiones |
| **Slicing (rebanado)** | `arr[1:5]`, `arr[1:5:2]` | Extraer porciones del array con paso |
| **Slicing en 2D** | `arr[0:2, 1:4]` | Rebanado en arrays multidimensionales |
| **Tipos de datos (`dtype`)** | `arr.dtype`, `astype('i')` | Ver y convertir el tipo de los elementos |
| **Búsqueda condicional** | `np.where(arr == 4)` | Encontrar índices que cumplen una condición |
| **Búsqueda ordenada** | `np.searchsorted(arr, 7)` | Encontrar posición de inserción en array ordenado |
| **Ordenamiento** | `np.sort(arr)` | Ordenar arrays de 1D y 2D |
| **Filtros** | `arr[arr > 42]` | Filtrar elementos por condición booleana |
| **Números aleatorios** | `random.randint()`, `random.rand()`, `random.choice()` | Generación de enteros, flotantes y elecciones aleatorias |
| **Selección con probabilidades** | `random.choice([...], p=[0.2, 0.8])` | Elección aleatoria con distribución de probabilidad personalizada |
| **Conversión a booleano** | `astype(bool)` | Convertir array numérico a booleanos |

## 🔹 Ejemplos de código extraídos del archivo

### Acceso a elementos con índices

```python
arr = np.array([[1,2,3,4,5], [6,7,8,9,10]])
print('5to elemento de la 2da fila: ', arr[1, 4])  # Output: 10

arr = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print("1er elemento de la 2da matriz, 2da fila: ", arr[1, 1, 0])  # Output: 7
```

### Índices negativos

```python
arr = np.array([[1,2,3,4,5], [6,7,8,9,10]])
print('Último elemento del 2do array: ', arr[1, -1])  # Output: 10
```

### Dimensiones del array

```python
a = np.array(42)                                    # 0 dimensiones
b = np.array([1, 2, 3, 4, 5])                      # 1 dimensión
c = np.array([[1, 2, 3], [4, 5, 6]])               # 2 dimensiones
d = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])  # 3 dimensiones

print(a.ndim)  # 0
print(b.ndim)  # 1
print(c.ndim)  # 2
print(d.ndim)  # 3
```

### Forzar dimensiones con `ndmin`

```python
arr = np.array([1, 2, 3, 4], ndmin=5)
print(arr)
print('número de dimensiones:', arr.ndim)  # 5
```

### Slicing (rebanado) en 1D

```python
arr = np.array([1, 2, 3, 4, 5, 6, 7])
print(arr[1:5])      # [2 3 4 5]
print(arr[4:])       # [5 6 7]
print(arr[-3:-1])    # [5 6]
print(arr[1:5:2])    # [2 4]
print(arr[::2])      # [1 3 5 7]

# Slicing con diferentes pasos
arr1 = np.array([10, 15, 20, 25, 30, 35, 40])
print(arr1[::2])     # [10 20 30 40] (saltando 2 posiciones)
print(arr[1:4:2])    # [2 4] (desde índice 1 al 4, paso 2)
print(arr[1:6:2])    # [2 4 6] (desde índice 1 al 6, paso 2)
print(arr[1:6:1])    # [2 3 4 5 6] (desde índice 1 al 6, paso 1)
```

### Slicing en 2D

```python
arr = np.array([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]])
print(arr[1, 1:4])     # [7 8 9]
print(arr[0:2, 2])     # [3 8]
print(arr[0:2, 1:4])   # [[2 3 4] [7 8 9]]
print(arr[0:2, 1:5])   # [[2 3 4 5] [7 8 9 10]] (columnas 1 a 4)
```

### Tipos de datos (`dtype`)

```python
arr = np.array([1, 2, 3, 4])
print(arr.dtype)  # int64

arr = np.array(['apple', 'banana', 'cherry'])
print(arr.dtype)  # <U6 (tipo string Unicode)

arr = np.array([1, 2, 3, 4], dtype='S')
print(arr.dtype)  # |S1 (tipo string byte)

arr = np.array([1, 2, 3, 4], dtype='i4')
print(arr.dtype)  # int32

arr = np.array([1.1, 2.1, 3.1])
newarr = arr.astype('i')
print(newarr)       # [1 2 3]
print(newarr.dtype) # int32
```

### Búsqueda condicional con `np.where`

```python
arr = np.array([1, 2, 3, 4, 5, 4, 4])
x = np.where(arr == 4)
print(x)  # (array([3, 5, 6]),)

arr = np.array([10, 14, 93, 41, 8, 7])
x = np.where(arr % 2 == 1)
print(x)  # (array([2, 3, 5]),) → índices de los impares

x = np.where(arr % 2 == 0)
print(x)  # (array([0, 1, 4]),) → índices de los pares
```

### Búsqueda ordenada con `np.searchsorted`

```python
arr = np.array([6, 7, 8, 9])
x = np.searchsorted(arr, 7)
print(x)  # 1

x = np.searchsorted(arr, 7, side='right')
print(x)  # 2

arr = np.array([1, 3, 5, 7])
x = np.searchsorted(arr, [2, 4, 6])
print(x)  # [1 2 3]
```

### Ordenamiento con `np.sort`

```python
arr = np.array([3, 2, 0, 1])
print(np.sort(arr))  # [0 1 2 3]

arr = np.array(['banana', 'cherry', 'apple'])
print(np.sort(arr))  # ['apple' 'banana' 'cherry']

arr = np.array([[3, 2, 4], [5, 0, 1]])
print(np.sort(arr))  # [[2 3 4] [0 1 5]]
```

### Filtros booleanos

```python
arr = np.array([41, 42, 43, 44])
filter_arr = arr > 42
newarr = arr[filter_arr]
print(filter_arr)  # [False False  True  True]
print(newarr)      # [43 44]

arr = np.array([1, 2, 3, 4, 5, 6, 7])
filter_arr = arr % 2 == 0
newarr = arr[filter_arr]
print(filter_arr)  # [ True False  True False  True False  True]
print(newarr)      # [2 4 6]
```

### Números aleatorios con `numpy.random`

```python
from numpy import random

x = random.randint(100)          # Entero aleatorio entre 0 y 100
x = random.rand()                # Flotante aleatorio entre 0 y 1
x = random.randint(100, size=(5))  # Array 1D de 5 enteros aleatorios
x = random.randint(100, size=(3, 5))  # Array 2D de 3×5 enteros aleatorios
x = random.rand(5)               # Array 1D de 5 flotantes aleatorios
x = random.choice([3, 5, 7, 9])  # Elige un elemento aleatorio de la lista
x = random.choice([3, 5, 7, 9], size=(3, 5))  # Array 2D de 3×5 con elecciones aleatorias

# Selección aleatoria con probabilidades personalizadas
x = np.random.choice([0, 1], size=(2, 3))  # Array 2D de 2×3 con valores 0 o 1
x = np.random.choice(['red', 'green'], size=3, p=[0.2, 0.8])  # 3 elecciones con 20% y 80% de probabilidad
x = np.random.choice(['red', 'green'], size=(2, 3), p=[0.2, 0.8])  # Array 2D de 2×3 con probabilidades
```

### Conversión a booleano

```python
arr = np.array([-1, 0, 1])
newarr = arr.astype(bool)
print(newarr)  # [ True False  True]
```

## 🔹 Ejecutar el script

```bash
python array_python.py
```

Cada bloque del script imprime su resultado en consola, permitiendo ver en vivo cómo funciona cada operación.

---

## 📁 Archivos del repositorio

| Archivo | Descripción |
|---------|-------------|
| `word_counter.py` | Contador de palabras con base de datos SQLite |
| `array_python.py` | Ejercicios de arrays con NumPy |
| `ejemplo.txt` | Archivo de texto de ejemplo |
| `evangelio_san_marcos.txt` | Archivo de texto de ejemplo adicional |
| `palabras.db` | Base de datos SQLite generada por `word_counter.py` |
| `README.md` | Este archivo |