"""
HERRAMIENTAS EXTRA DEL WHILE: break, continue y while True

Existen dos palabras clave para controlar un bucle desde adentro:
- break: corta el bucle de golpe y sale afuera, sin importar la condición.
- continue: salta lo que queda de la vuelta actual y vuelve arriba a evaluar.
"""

# ---------------------------------------------------------
# 1. break -> Cortar el bucle antes de tiempo
# ---------------------------------------------------------
# Muy usado cuando buscamos algo o damos un límite de intentos.

intentos = 0

while intentos < 3:
    pin = input("Ingresá tu PIN de 4 dígitos: ")
    intentos += 1
    
    if pin == "1234":
        print("¡PIN correcto! Bienvenido.")
        break   # Sale del while inmediatamente, no gasta más intentos
    else:
        print("PIN incorrecto.")


# ---------------------------------------------------------
# 2. while True + break -> Bucle infinito controlado
# ---------------------------------------------------------
# Muchos programadores prefieren arrancar con 'while True:' (siempre verdadero)
# y decidir adentro con un 'if' cuándo cortar usando 'break'.

while True:
    palabra = input("Escribí 'salir' para terminar: ").strip().lower()
    
    if palabra == "salir":
        print("¡Nos vemos!")
        break
        
    print("Escribiste:", palabra)


# ---------------------------------------------------------
# 3. continue -> Saltear una vuelta
# ---------------------------------------------------------
# Ejemplo: imprimir los números del 1 al 5, pero salteando el 3.

numero = 0

while numero < 5:
    numero += 1
    
    if numero == 3:
        continue   # Ignora el print de abajo y vuelve al inicio del while
        
    print("Número:", numero)