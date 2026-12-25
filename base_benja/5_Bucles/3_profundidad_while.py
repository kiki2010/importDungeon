"""
WHILE EN PROFUNDIDAD: Validaciones con input() y Acumuladores

El verdadero poder del 'while' aparece cuando lo combinamos con input(),
porque nos permite repetir una pregunta hasta que el usuario haga algo válido.
"""

# ---------------------------------------------------------
# 1. VALIDAR UNA CONTRASEÑA (Repetir hasta acertar)
# ---------------------------------------------------------

clave_secreta = "python123"
intento = input("Ingresá la contraseña: ")

while intento != clave_secreta:
    print("Contraseña incorrecta. Probá de nuevo.")
    intento = input("Ingresá la contraseña: ")

print("¡Acceso concedido!")


# ---------------------------------------------------------
# 2. ACUMULADOR (Sumar datos que ingresa el usuario)
# ---------------------------------------------------------
# Supongamos que queremos sumar precios hasta que el usuario escriba 0.

total = 0
precio = float(input("Ingresá el precio del producto (0 para terminar): $"))

while precio != 0:
    total = total + precio
    precio = float(input("Ingresá otro precio (0 para terminar): $"))

print("El total a pagar es: $", total)


# ---------------------------------------------------------
# 3. MENÚ INTERACTIVO QUE NO SE CIERRA SOLO
# ---------------------------------------------------------

opcion = ""

while opcion != "3":
    print("MENÚ ---")
    print("1. Saludar")
    print("2. Decir la hora")
    print("3. Salir")
    
    opcion = input("Elegí una opción: ")
    
    if opcion == "1":
        print("¡Hola! Qué bueno verte.")
    elif opcion == "2":
        print("Es hora de programar en Python.")
    elif opcion == "3":
        print("Cerrando programa...")
    else:
        print("Opción inválida, elegí 1, 2 o 3.")
