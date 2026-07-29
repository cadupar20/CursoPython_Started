"""
Este ejemplo es para aprender a crear un array en python.

No requiere el uso de librerias externas para crear un array

Se utiliza un array de 3 dimensiones de una lista anidada (Python Lists (Nested Lists))
"""
#The most basic way to create a 3D array is using nested lists in Python

# Creating a 3D array (2x3x4) using nested lists
my_3d_array = [
    [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]],
    [[13, 14, 15, 16], [17, 18, 19, 20], [21, 22, 23, 24]]
]

# En este ejemplo se imprimer la posiciones de la matriz 3D 2x3x4
# que valor es en la posiciones [0][1][2] en la matriz?

# Accessing elements
print(my_3d_array[0][1][2]) # Output: 7


"""
Hora incorporo el uso de numpy para crear un array 3D

"""
import numpy as np

# Creating a 3D array (2x3x4) using numpy
mi_3d_array = np.array([
    [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]],
    [[13, 14, 15, 16], [17, 18, 19, 20], [21, 22, 23, 24]]
])

#Acceso a los elementos
print(mi_3d_array[0][1][2]) # Output: 7

print(mi_3d_array[0, 1, 2]) # Output: 7

# Creating a 2D array
arr = np.array([[1,2,3,4,5], [6,7,8,9,10]])

# Acceso a la 5ta posiciones de la 2da fila
print('5to elemento de la 2da fila: ', arr[1, 4]) # Output: 10


#Creating a 3D array
arr1 = np.array([[[1, 2, 3], [4, 5, 6]], 
                [[7, 8, 9], [10, 11, 12]]])

# Acceso al 3er elemento del 2do array de la 1ra matriz
print('3er elemento del 2do array de la 1ra matriz: ',arr1[0, 1, 2]) # Output: 6


arr = np.array([[1,2,3,4,5], [6,7,8,9,10]])

# Acceso al ultimo elemento del 2do array
print('Ultimo elemento del 2do array: ', arr[1, -1])


arr = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])

# Acceso al 1er elemento de la 2da matriz, de a la 2da fila
print("1er elemento de la 2da matriz, de a la 2da fila: ",arr[1, 1, 0])


arr = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])

# Array 3D de 2x2x3
print(arr)

arr = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])

# Array 3D de 2x2x3
print(arr)

# Acceso al 2do elemento de la 2da matriz, de la 2da fila
print (arr[1,1,1]) # Output: 11

# Dimensiones del array arr
print (f"Dimension del array: {arr}: ",arr.ndim)

a = np.array(42)
b = np.array([1, 2, 3, 4, 5])
c = np.array([[1, 2, 3], [4, 5, 6]])
d = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])

# Dimensiones de cada Array
print(a.ndim)
print(b.ndim)
print(c.ndim)
print(d.ndim)

#Create an array with 5 dimensions and verify that it has 5 dimensions:
arr = np.array([1, 2, 3, 4], ndmin=5)

print(arr)
print('numbero de dimensiones :', arr.ndim)

# Array with Data Type String
arr = np.array([1, 2, 3, 4], dtype='S')

# Array slicing
arr = np.array([1, 2, 3, 4, 5, 6, 7])

# Corte elementos del índice 1 al índice 5 de la siguiente matriz:
print(arr[1:5])


arr = np.array([1, 2, 3, 4, 5, 6, 7])

# Cortar elementos desde el índice 4 hasta el final de la matriz:
print(arr[4:])

arr = np.array([1, 2, 3, 4, 5, 6, 7])

# Corte desde el índice 3 desde el final hasta el índice 1 desde el final:
print(arr[-3:-1])

# Define un array con 7 elementos:
arr = np.array([1, 2, 3, 4, 5, 6, 7])

# Devuelve todos los demás elementos del índice 1 al índice 5:
print(arr[1:5:2])

# Define un array con 7 elementos:
arr = np.array([1, 2, 3, 4, 5, 6, 7])

# Devuelve todos los demás elementos de toda la matriz:
print(arr[::1]) #[ 1  2  3  4  5  6  7  8  9 10 11 12 13 14]

# Devuelve saltando una posiciones:
print(arr[::2]) #[ 1  3  5  7  9 11 13]

# Devuelve saltando 3 posiciones:
print(arr[::3]) #[ 1  4  7 10 13]

arr1 = np.array([10, 15, 20, 25, 30, 35, 40])
print(arr1[::2]) # Output: [10 20 30 40] Saltando 2 posiciones

# Define un array con 2 filas y 5 columnas:
arr = np.array([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]])

# Devuelve desde el segundo elemento, corte los elementos del índice 1 al índice 4 (no incluido):
print(arr[1, 1:4]) #[7 8 9]

# Devuelve los elementos del índice 0 y 1
print(arr[0:2, 2]) #[3 8]

# devuelve los elementos de 2 posicion a 4ta poscion, de la 1ra y 2da fila
print(arr[0:2, 1:4]) #[[2 3 4],[7 8 9]]

# devuelve los elementos de 2 posicion a 5ta posicion, de la 1ra y 2da fila
print(arr[0:2, 1:5]) #[[2 3 4 5],[7 8 9 10]]

# Define un array con 7 elementos:
arr = np.array([10, 15, 20, 25, 30, 35, 40])

# devuelve los elementos del array desde la posicion 2 hasta el final la 5ta posicion, imprimiendo solo los impares
print(arr[1:4:2]) #[15 25]

# devuelve los elementos del array desde la posicion 2 hasta el final la 6ta posicion, imprimiendo solo los impares
print(arr[1:6:2]) #[15 25 35]

# devuelve los elementos del array desde la posicion 2 hasta el final la 6ta posicion, imprimiendo 
print(arr[1:6:1]) #[15 20 25 30 35]

# Define un array con 7 elementos:
arr = np.array([1, 2, 3, 4, 5, 4, 4])

# Encuentre los índices donde los valores son 4:
x = np.where(arr == 4)
print(f'donde encuentro el numero 4 dentro del array? {arr}, posiciones',x) # Output: (array([3, 5, 6]),)

# Define un array con 4 elementos del tipo entero:
arr = np.array([1, 2, 3, 4])
print(arr.dtype) # Output: int64

# Define un array con 3 elementos del tipo string:
arr = np.array(['apple', 'banana', 'cherry'])
print(arr.dtype) # Output: <U6

# Define un array con 4 elementos, declarando el tipo de dato como string:
arr = np.array([1, 2, 3, 4], dtype='S')
print(arr)
print(arr.dtype) # Output: |S1

# Define un array con 4 elementos, declarando el tipo de dato como entero:
arr = np.array([1, 2, 3, 4], dtype='i4')
print(arr)
print(arr.dtype) # Output: int32

# Define un array con 3 elementos, declarando el tipo de dato como float:
arr = np.array([1.1, 2.1, 3.1])
newarr = arr.astype('i')
print(newarr) # Output: [1 2 3]
print(newarr.dtype) # Output: int32

# Define un array con 5 elementos:
arr = np.array([10, 14, 93, 41, 8, 7])
# Encuentre los índices donde los valores son impares:
x = np.where(arr%2 == 1)
print(x) #Output: (array([2, 3, 5]),)

# Define un array con 6 elementos:
arr = np.array([10, 14, 93, 41, 8, 7])
# Encuentre los índices donde los valores son pares:
x = np.where(arr%2 == 0)
print(x) #Output: (array([0, 1, 3, 4, 6]),)

# Define un array con 4 elementos:
arr = np.array([6, 7, 8, 9])
# Encuentre los índices donde se debe insertar el valor 7:
x = np.searchsorted(arr, 7)
print(x) #Output: 1

# Encuentre los índices donde se debe insertar el valor 7 iniciando desde la derecha:
x = np.searchsorted(arr, 7, side='right')
print(x) #Output: 2

# Define un array con 4 elementos:
arr = np.array([1, 3, 5, 7])
# Encuentra los índices donde se deben insertar los valores 2, 4 y 6:
x = np.searchsorted(arr, [2, 4, 6])
print(x) # output: [1 2 3]

# Define an array and sort the array
arr = np.array([3, 2, 0, 1])
print(np.sort(arr)) # Sort the array

# Define an array and sort the array alfabeticamente
arr = np.array(['banana', 'cherry', 'apple'])
print(np.sort(arr)) # Sort the array alfabeticamente

arr = np.array([[3, 2, 4], [5, 0, 1]])
print(np.sort(arr)) # Sort the array de 2 dimensiones

# Copiar un array
import numpy as np
arr = np.array([1, 2, 3, 4, 5])
x = arr.copy() # Output: [1 2 3 4 5]
arr[0] = 42 # Modifica el 1er elemento
print(arr)
print(x)

# Vista de un array
import numpy as np
arr = np.array([1, 2, 3, 4, 5])
x = arr.view() # Hace un vista del array (espeja el array)
arr[0] = 42 # Modifica el 1er elemento

print(arr)
print(x)
"""Salida:
[42 2 3 4 5]
[42 2 3 4 5]
"""

# Obtener las dimensiones de los arrays
# con shape podes conocer la estructura del array, saber cuántas filas, columnas o dimensiones tiene antes de operar con él
import numpy as np
arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8]])
print(arr.shape) # Output: (2, 4) son las dimensiones del array en tupla

a = np.array([1, 2, 3, 4, 5])
print(a.shape)  # (5,) → 1 dimensión, 5 elementos

b = np.array([[1, 2, 3], [4, 5, 6]])
print(b.shape)  # (2, 3) → 2 filas, 3 columnas

c = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print(c.shape)  # (2, 2, 2) → 2 matrices, 2 filas, 2 columnas

# Redimensionar un array
import numpy as np
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]) # 12 elementos de 1 dimension
newarr = arr.reshape(4, 3) # Redimensiona el array a 4 filas y 3 columnas (cambia el tamaño del array 4x3)
print(newarr)
"""Salida:
[[ 1  2  3]
 [ 4  5  6]
 [ 7  8  9]
 [10 11 12]]
"""
# Otros ejemplo de Redimensionar un array con Reshape
newarr1 = arr.reshape(2, 3, 2) # Redimensiona el array a 2 matrices de 3 filas y 2 columnas
print(newarr1)
"""Salida:
[[[ 1  2]
  [ 3  4]
  [ 5  6]]

 [[ 7  8]
  [ 9 10]
  [11 12]]]
"""

arr1 = np.array([1, 2, 3, 4, 5, 6, 7, 8]) # 8 elementos
newarr2 = arr1.reshape(4, 2) # Redimensiona el array a 4 filas y 2 columnas
print(newarr2)
"""Salida:
[[1 2]
 [3 4]
 [5 6]
 [7 8]]
"""

arr = np.array([[1, 2, 3], [4, 5, 6]]) # 2 filas y 3 columnas
newarr = arr.reshape(-1) # Redimensiona el array a 1 dimension
print(newarr)
"""Salida:
[1 2 3 4 5 6]
"""

import numpy as np
arr = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]]) # 2 matrices de 2 filas y 3 columnas

# Acceder a los elementos del array
for x in arr:
  print(x)
"""Salida:
[[1 2 3]
 [4 5 6]]
[[7 8 9]
 [10 11 12]]
"""

# Acceder a los elementos del array
for x in arr:
  for y in x:
    for z in y:
      print(z)
"""Salida:
1
2
3
4
5
6
7
8
9
10
11
12
"""

# Definir un array de 4 elementos:
arr = np.array([41, 42, 43, 44])
# Encuentre los índices donde los valores son mayores a 42
filter_arr = arr > 42 # Asigna valores booleanos a un array cuando el valor es mayor a 42 es True, de lo contrario es False
# Generar un nuevo array con los elementos filtrados
newarr = arr[filter_arr]

# Imprimir los indices array filtrado
print(filter_arr) # Output: [False False  True  True]
# Imprimir el array filtrado con los valores mayores a 42
print(newarr) # Output: [43 44]

# Definir un array de 7 elementos:
arr = np.array([1, 2, 3, 4, 5, 6, 7])
# Encuentre los índices donde los valores son pares:
filter_arr = arr % 2 == 0
# Generar un nuevo array con los elementos filtrados
newarr = arr[filter_arr]

print(filter_arr) # Output: [ True False  True False  True False  True]
print(newarr) # Output: [2 4 6]

# Generar un numero aleatorio utilizando la libreria numpy y el modulo random
from numpy import random
x = random.randint(100) # generate random integer number between 0 and 100
print(x) # Output: random number between 0 and 100

x = random.rand() # Output: random float number between 0 and 1
print(x)

x=random.randint(100, size=(5)) # Output: random integer number between 0 and 100 in a 1D array of 5 elements
print(x) # Example: [45  7  3  2  5]

x = random.randint(100, size=(3, 5)) # Output: random integer number between 0 and 100 in a 2D array of 3x5 elements
print(x)
"""
[[90 99 11 30 34] 
 [66 40 63 36 37] 
 [63 35 89 51 58]]
"""

x = random.rand(5) # Output: random float number between 0 and 1 in a 1D array of 5 elements
print(x) # Output example: [0.5815334 0.1170553 0.2291504 0.1775694 0.3252015]

# Elija un elemento aleatorio entre 3, 5, 7 y 9
x = random.choice([3, 5, 7, 9]) # Output: random integer number between 3 and 9
print(x) #Output choice example: 7


x=random.randint(100, size=(2)) # Output: random integer number between 0 and 100 in a 1D array of 2 elements
print(x) # will be a 1-D array containing 2 random integers from 0 to 100

# Elije numeros aleatorios entre 3, 5, 7 y 9 para un array de 3x5
x = random.choice([3, 5, 7, 9], size=(3, 5)) # Output: random integer number between 3 and 9 in a 2D array of 3x5
print(x)
"""
[[5 9 7 5 9] 
 [3 7 7 9 7] 
 [3 7 9 9 5]]
 """

import numpy as np
res= np.random.choice([0, 1], size=(2, 3)) # Output: random integer number between 0 and 1 in a 2D array of 2x3
print(res)
"""
[[0 0 1]
 [1 1 1]]
"""

import numpy as np
res= np.random.choice(['red', 'green'], size=3, p=[0.2, 0.8]) # Output: random choice between 'red' and 'green' with probability 0.2 and 0.8
print(res)
"""
['green' 'green' 'red']
"""

res= np.random.choice(['red', 'green'], size=(2, 3), p=[0.2, 0.8]) # Output: random choice between 'red' and 'green' with probability 0.2 and 0.8
print(res)
"""
[['green' 'red' 'green']
 ['green' 'green' 'green']]
"""

 x = random.rand() # Output: random float number between 0 and 1
print(x)

arr = np.array([-1, 0, 1])
newarr = arr.astype(bool) # define un array de booleanos a partir de un array de 0 y 1
print(newarr) # Output: [ True False  True]

"""
Distribución Normal de probabilidad en numpy
============================================
3 parametros:
loc - (Medio) donde existe el pico de la campana.
scale - (desviación estándar) qué tan plana debe ser la distribución del gráfico.
size: la forma de la matriz devuelta.
"""
from numpy import random
x = random.normal(loc=1, scale=2, size=(2, 3)) #Genera una distribución normal aleatoria de tamaño 2x3 con media en 1 y desviación estándar de 2
print(x)
"""
[[ 2.33027124  2.35728816 -1.64168177]
 [-0.40778729  1.44777538 -0.73707873]]
"""

x = random.normal(size=(2, 3)) #Genera una distribución normal aleatoria de tamaño 2x3
print(x)
"""
[[ 0.8579759   1.8409915   0.86296086]
 [-0.49221627 -1.59730506 -1.95706239]]
 """
 
import numpy as np
arr = np.array([[3, 2, 4], [5, 0, 1]]) # Array de 2x3
print(np.sort(arr)) # Sort the array
"""Salida:
[[2 3 4]
 [0 1 5]]
"""