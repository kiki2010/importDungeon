"""
ÍNDICES Y CORTES (Cómo acceder y modificar elementos)

Para sacar algo de una lista, necesitás saber en qué posición está.
A esa posición se la llama ÍNDICE.

¡REGLA DE ORO EN PYTHON!:
Siempre se empieza a contar desde el 0, NO desde el 1.
"""

#             0          1         2          3
equipos = ["River", "Boca", "Racing", "Independiente"]


# ---------------------------------------------------------
# 1. LEER UN ELEMENTO POR SU ÍNDICE
# ---------------------------------------------------------

print("Primer elemento (índice 0):", equipos[0])    # River
print("Tercer elemento (índice 2):", equipos[2])    # Racing


# ---------------------------------------------------------
# 2. ÍNDICES NEGATIVOS (Contar desde el final)
# ---------------------------------------------------------
# Muy útil cuando no sabés qué tan larga es la lista pero querés el último.

print("Último elemento (-1):", equipos[-1])         # Independiente
print("Anteúltimo (-2):", equipos[-2])              # Racing


# ---------------------------------------------------------
# 3. MODIFICAR UN ELEMENTO EXISTENTE
# ---------------------------------------------------------
# Como las listas son modificables, podés pisar un valor usando su índice.

print("Antes:", equipos)
equipos[1] = "San Lorenzo"   # Cambia "Boca" (posición 1) por "San Lorenzo"
print("Después:", equipos)


# ---------------------------------------------------------
# 4. SLICING / CORTES (Sacar un pedazo de la lista)
# ---------------------------------------------------------
# Sintaxis: lista[inicio : fin]
# Recordá que igual que en range(), el índice 'fin' NO se incluye.

numeros = [10, 20, 30, 40, 50, 60]

print(numeros[1:4])    # Índices 1, 2 y 3 -> [20, 30, 40]
print(numeros[:3])     # Desde el principio hasta el 2 -> [10, 20, 30]
print(numeros[3:])     # Desde el 3 hasta el final -> [40, 50, 60]
