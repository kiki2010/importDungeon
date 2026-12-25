"""
INTRODUCCIÓN A LOS LOOPS / BUCLES (Repetición de código)

Hasta ahora, todo el código que escribíamos se ejecutaba una sola vez,
de arriba hacia abajo. Si querías saludar 5 veces, tenías que escribir
5 veces el print().

Los LOOPS (bucles) sirven para repetir un bloque de código automáticamente
todas las veces que necesites, sin tener que copiar y pegar líneas.
"""

# ---------------------------------------------------------
# LOS DOS TIPOS DE BUCLES EN PYTHON
# ---------------------------------------------------------
# En Python existen 2 herramientas principales para repetir cosas:
#
# 1. Bucle WHILE ("mientras"):
#    Repite un bloque MIENTRAS se cumpla una condición (como un 'if' que se repite).
#    Se usa cuando NO sabés cuántas vueltas va a dar el programa
#    (ej: pedir una contraseña hasta que el usuario acierte).
#
# 2. Bucle FOR ("para"):
#    Repite un bloque una cantidad exacta de veces o recorre elementos uno por uno.
#    Se usa cuando SÍ sabés cuántas veces querés repetir algo
#    (ej: contar del 1 al 10, o revisar cada letra de una palabra).


# ---------------------------------------------------------
# VISTAZO RÁPIDO (Solo para ver cómo lucen)
# ---------------------------------------------------------

# Ejemplo de WHILE (repite mientras contador sea menor o igual a 3)
contador = 1
while contador <= 3:
    print("Vuelta del while:", contador)
    contador = contador + 1


# Ejemplo de FOR (repite exactamente 3 veces)
for numero in range(1, 4):
    print("Vuelta del for:", numero)


"""
En las dos carpetas que siguen vas a ver cada uno en detalle:
- Carpeta 1: Todo sobre WHILE (condiciones, contadores, break/continue y ejercicios).
- Carpeta 2: Todo sobre FOR (range, recorridos, acumuladores y ejercicios).
"""