"""
INPUT EN PROFUNDIDAD: Conversión de tipos (Casting) y Condicionales

Como input() devuelve siempre texto (str), si queremos hacer cálculos
matemáticos o comparar valores (>, <, >=), necesitamos convertir ese dato
a número usando int() o float().
"""

# ---------------------------------------------------------
# 1. CONVERTIR A NÚMERO ENTERO -> int()
# ---------------------------------------------------------
# Se usa para edades, cantidades, años, etc.

anio_nacimiento = int(input("¿En qué año naciste? "))
edad = 2026 - anio_nacimiento

print("Tenés aproximadamente", edad, "años.")


# ---------------------------------------------------------
# 2. CONVERTIR A NÚMERO CON DECIMALES -> float()
# ---------------------------------------------------------
# Se usa para precios, alturas, notas, pesos, etc.
# Ojo: los decimales en Python van con PUNTO (.), no con coma.

precio = float(input("Ingresá el precio del producto: $"))
precio_con_iva = precio * 1.21

print("El precio final con IVA es: $", precio_con_iva)


# ---------------------------------------------------------
# 3. COMBINANDO INPUT CON CONDICIONALES (if / elif / else)
# ---------------------------------------------------------
# Una vez convertido a número, ya podemos hacerle preguntas al código.

nota = float(input("Ingresá tu nota del examen: "))

if nota >= 7:
    print("¡Promocionaste la materia!")
elif nota >= 4:
    print("Aprobaste, pero vas a final.")
else:
    print("Desaprobaste, a seguir practicando.")