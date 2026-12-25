"""
BUCLE FOR: Explicación y Estructura Básica

'for' significa PARA.
A diferencia del while (que depende de una condición), el bucle 'for'
se usa cuando sabemos cuántas veces queremos repetir algo o cuando
queremos recorrer una secuencia elemento por elemento.

Cuando se utiliza un bucle for, es acompañado por una variable que va a sufrir variaciones 
cuando se repita el bucle dependiendo de la condicion que le hayamos puesto,
esta variable se la suele llamar: i

La herramienta principal que acompaña al for es: range()
"""

# ---------------------------------------------------------
# 1. USANDO range(cantidad) -> Repetir N veces
# ---------------------------------------------------------
# OJO: Python siempre empieza a contar desde el 0.
# range(5) genera los números: 0, 1, 2, 3, 4 (son 5 vueltas en total).

for i in range(5):
    print("Hola, esta es la vuelta número:", i)


# ---------------------------------------------------------
# 2. USANDO range(inicio, fin) -> Elegir dónde empieza y termina
# ---------------------------------------------------------
# IMPORTANTE: el número de 'fin' NUNCA se incluye (frena uno antes).
# Si querés contar del 1 al 5, tenés que poner range(1, 6).

for numero in range(1, 6):
    print("Contando:", numero)


# ---------------------------------------------------------
# 3. USANDO range(inicio, fin, paso) -> Saltar de a N números
# ---------------------------------------------------------
# El tercer número indica de cuánto en cuánto avanza.

for par in range(0, 11, 2):
    print("Número par:", par)