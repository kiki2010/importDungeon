"""
LISTAS + BUCLES (El combo más poderoso de Python)

Una lista sola sirve para guardar datos, pero cuando la combinás
con 'for', 'while' e 'input()', podés procesar cientos de datos automáticamente.
"""

# ---------------------------------------------------------
# 1. RECORRER UNA LISTA CON 'for'
# ---------------------------------------------------------
# En cada vuelta, la variable 'precio' toma el valor de un elemento de la lista.

precios = [1000, 2500, 500, 4000]
total = 0

for precio in precios:
    print("Sumando producto de $", precio)
    total += precio

print("Total a pagar: $", total)


# ---------------------------------------------------------
# 2. FILTRAR ELEMENTOS CON 'for' + 'if'
# ---------------------------------------------------------
# Ejemplo: separar solo las notas aprobadas (7 o más) en una lista nueva.

notas = [4, 8, 9, 5, 7, 10, 3]
aprobados = []

for nota in notas:
    if nota >= 7:
        aprobados.append(nota)

print("Todas las notas:", notas)
print("Solo aprobados:", aprobados)


# ---------------------------------------------------------
# 3. LLENAR UNA LISTA DESDE CERO CON 'input()'
# ---------------------------------------------------------
# Muy común en programas reales: arrancamos vacía y el usuario la va cargando.

invitados = []

cantidad = int(input("¿Cuántos invitados vas a cargar? "))

for i in range(cantidad):
    nombre = input(f"Ingresá el nombre del invitado {i + 1}: ").strip().title()
    invitados.append(nombre)

print("Lista final de invitados:", invitados)
