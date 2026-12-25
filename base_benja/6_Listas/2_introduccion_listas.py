"""
INTRODUCCIÓN A LAS LISTAS (Guardar muchos datos en una sola variable)

Hasta ahora, si querías guardar 5 notas o 4 nombres, necesitabas
crear 5 variables distintas:
nota1 = 8
nota2 = 6
nota3 = 9 ... (¡imposible si son 100 datos!)

Una LISTA es como una mochila o una caja con compartimentos numerados,
donde podés guardar muchos datos juntos adentro de UNA SOLA variable.
"""

# ---------------------------------------------------------
# 1. CÓMO SE CREA UNA LISTA
# ---------------------------------------------------------
# Se escriben entre corchetes [ ] y los elementos se separan con comas.

frutas = ["manzana", "banana", "naranja", "uva"]
numeros = [10, 25, 30, 45, 50]
lista_vacia = []   # También podés arrancar una lista vacía para llenarla después

print(frutas)
print(numeros)


# ---------------------------------------------------------
# 2. CARACTERÍSTICAS CLAVE DE LAS LISTAS
# ---------------------------------------------------------
# - Son ORDENADAS: mantienen el orden en que guardaste las cosas.
# - Son MODIFICABLES: podés agregar, borrar o cambiar elementos cuando quieras.
# - Pueden mezclar tipos de datos (texto, números, booleanos),
#   aunque lo más normal es guardar cosas del mismo tipo.

mezcla = ["Lucas", 25, True, 1.78]


# ---------------------------------------------------------
# 3. LO QUE VAMOS A VER EN LOS PRÓXIMOS ARCHIVOS
# ---------------------------------------------------------
# 1. Cómo sacar o cambiar un dato puntual usando su posición (Índices).
# 2. Cómo agregar, quitar y ordenar elementos (Métodos de listas).
# 3. Cómo recorrer listas automáticamente usando 'for' y llenarlas con 'input()'.
# 4. Ejercicios dinámicos para practicar paso a paso.
