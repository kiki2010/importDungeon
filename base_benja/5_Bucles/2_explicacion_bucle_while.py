"""
BUCLE WHILE: Explicación y Estructura Básica

'while' significa MIENTRAS.
Funciona igual que un 'if': evalúa una pregunta (True o False).
La diferencia es que cuando termina el bloque indentado, vuelve arriba
a preguntar de nuevo. Recién sale cuando la condición da False.
"""

# ---------------------------------------------------------
# 1. EL CONTADOR (La estructura más clásica del while)
# ---------------------------------------------------------
# Para controlar cuántas veces se repite, usamos una variable que va cambiando
# en cada vuelta.

vuelta = 1

while vuelta <= 5:
    print("Esta es la vuelta número:", vuelta)
    vuelta = vuelta + 1   # ¡CLAVE! Si no sumamos 1, el bucle nunca termina

print("¡Terminó el bucle!")


# ---------------------------------------------------------
# 2. CUIDADO CON EL BUCLE INFINITO
# ---------------------------------------------------------
# Si la condición nunca se vuelve False, el programa queda atrapado
# repitiendo para siempre (se frena apretando Ctrl + C en la consola).
#
# Ejemplo de lo que NO hay que hacer:
# numero = 10
# while numero > 5:
#     print("Esto no frena nunca porque 'numero' siempre vale 10")


# ---------------------------------------------------------
# 3. CUENTA REGRESIVA (Restando en cada vuelta)
# ---------------------------------------------------------

segundos = 5

while segundos > 0:
    print("Despegue en:", segundos)
    segundos -= 1   # Es lo mismo que escribir: segundos = segundos - 1

print("¡Despegue!")