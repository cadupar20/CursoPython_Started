"""
EJEMPLO SENCILLO de re.findall()
=================================

La línea del word_counter.py es:
    palabras = re.findall(r"[a-zA-ZáéíóúüñÁÉÍÓÚÜÑ]+", contenido.lower())

Esto busca TODAS las ocurrencias del patrón en el texto y devuelve una LISTA.
"""

import re

# =============================================
# EJEMPLO 1: Extraer solo palabras (letras)
# =============================================
texto1 = "¡Hola! ¿Cómo estás? Esto, tiene: puntuación... y números 123."

# Sin re.findall - métodos tradicionales problemáticos:
print("=== EJEMPLO 1: Texto con puntuación ===")
print(f"Texto original: '{texto1}'")

# Usando split() - PROBLEMA: incluye puntuación
print(f"\nsplit() por espacios: {texto1.split()}")

# Usando re.findall - SOLUCIÓN: solo letras
palabras1 = re.findall(r"[a-zA-ZáéíóúüñÁÉÍÓÚÜÑ]+", texto1.lower())
print(f"re.findall(r'[a-zA-ZáéíóúüñÁÉÍÓÚÜÑ]+', texto): {palabras1}")
print()

# =============================================
# EJEMPLO 2: Desglose del patrón
# =============================================
print("=== EJEMPLO 2: Desglose del patrón ===")
print("Patrón: [a-zA-ZáéíóúüñÁÉÍÓÚÜÑ]+")
print('  [ ]  → "conjunto de caracteres" - coincide con UNO de los caracteres dentro')
print("  a-z  → cualquier letra minúscula de la 'a' a la 'z'")
print("  A-Z  → cualquier letra mayúscula de la 'A' a la 'Z'")
print("  áéíóúüñ → letras con acentos y ñ en minúscula")
print("  ÁÉÍÓÚÜÑ → letras con acentos y ñ en mayúscula")
print('  +    → "una o más veces" - agrupa letras consecutivas en una palabra')
print()

# =============================================
# EJEMPLO 3: Diferencia con split
# =============================================
print("=== EJEMPLO 3: Comparación split vs re.findall ===")
texto3 = "Python, Java y C++ son geniales!!! (y SQL también)"

print(f"Texto: '{texto3}'")
print(f"\nsplit():                 {texto3.split()}")
# ^ devuelve: ['Python,', 'Java', 'y', 'C++', 'son', 'geniales!!!', '(y', 'SQL', 'también)']
#    (con puntuación pegada a las palabras)

print(f"re.findall(patrón, texto): {re.findall(r'[a-zA-ZáéíóúüñÁÉÍÓÚÜÑ]+', texto3.lower())}")
# ^ devuelve: ['python', 'java', 'y', 'c', 'son', 'geniales', 'y', 'sql', 'también']
#    (solo letras, sin puntuación, todo en minúscula)
print()

# =============================================
# EJEMPLO 4: Simulando el paso a paso del word_counter
# =============================================
print("=== EJEMPLO 4: Simulación del word_counter.py ===")
texto_ejemplo = "Hola, mundo! Hola, Hola... mundo mundo."

print(f"1. Texto original: '{texto_ejemplo}'")
print(f"2. .lower():       '{texto_ejemplo.lower()}'")
print(f"3. re.findall():   {re.findall(r'[a-zA-ZáéíóúüñÁÉÍÓÚÜÑ]+', texto_ejemplo.lower())}")
# Resultado: ['hola', 'mundo', 'hola', 'hola', 'mundo', 'mundo']

print()
print("¡El patrón [a-zA-ZáéíóúüñÁÉÍÓÚÜÑ]+ encuentra SOLO letras!")
print("Ignora: espacios, números, signos de puntuación, etc.")