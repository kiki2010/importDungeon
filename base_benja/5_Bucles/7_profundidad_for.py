"""
FOR EN PROFUNDIDAD: Recorrer textos, Acumuladores y Condicionales

El bucle 'for' no solo sirve con range(). También puede recorrer
cualquier cosa que tenga elementos adentro, como una palabra (string).
Además, se lleva muy bien con los 'if' adentro de cada vuelta.
"""

# ---------------------------------------------------------
# 1. RECORRER UNA PALABRA LETRA POR LETRA
# ---------------------------------------------------------
# En cada vuelta, la variable 'letra' toma el valor del siguiente carácter.

palabra = "Python"

for letra in palabra:
    print("Letra:", letra)


# ---------------------------------------------------------
# 2. COMBINANDO FOR + IF (Filtrar o contar cosas)
# ---------------------------------------------------------
# Ejemplo: contar cuántas letras 'a' tiene una frase que escribe el usuario.

frase = input("Escribí una frase: ").lower()
contador_a = 0

for letra in frase:
    if letra == "a":
        contador_a += 1

print("La letra 'a' aparece", contador_a, "veces.")


# ---------------------------------------------------------
# 3. ACUMULADOR CON FOR (Sumar varios números pedidos)
# ---------------------------------------------------------
# Pedimos 4 notas al usuario y calculamos el promedio.

suma_notas = 0

for i in range(1, 5):
    nota = float(input(f"Ingresá la nota {i}: "))
    suma_notas = suma_notas + nota

promedio = suma_notas / 4
print("Tu promedio final es:", promedio)