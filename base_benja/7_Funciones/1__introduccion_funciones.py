"""
INTRODUCCIÓN A LAS FUNCIONES (Crear tus propias herramientas)

Hasta ahora estuviste usando funciones que ya vienen hechas en Python:
print(), input(), len(), int(), range()...

Pero, ¿qué pasa si en tu programa necesitás hacer la misma tarea 10 veces
(por ejemplo: calcular un descuento, saludar, o validar una nota)?
En vez de copiar y pegar el mismo código mil veces, creás tu propia FUNCIÓN.

Analogía: Una función es como una máquina o una receta. Le das un nombre,
le decís qué pasos tiene que hacer, y después la llamás cada vez que la necesitás.
"""

# ---------------------------------------------------------
# 1. CÓMO SE CREA Y SE USA UNA FUNCIÓN
# ---------------------------------------------------------
# Se usa la palabra clave 'def' (de definir), seguida del nombre y paréntesis ().
# OJO: Crear la función NO la ejecuta; para que funcione hay que LLAMARLA después.

# Paso 1: Definimos la función (armamos la máquina)
def saludar():
    print("¡Hola! Bienvenido al sistema.")
    print("Espero que tengas un gran día.")

# Paso 2: Llamamos a la función (apretamos el botón para que arranque)
saludar()
saludar()   # La podemos llamar todas las veces que queramos


# ---------------------------------------------------------
# 2. VENTAJAS DE USAR FUNCIONES
# ---------------------------------------------------------
# - No repetís código innecesariamente.
# - Si tenés que corregir un error, lo arreglás en UN solo lugar y se arregla en todos.
# - El programa queda mucho más ordenado y fácil de leer.


# ---------------------------------------------------------
# 3. LO QUE VAMOS A VER EN LOS PRÓXIMOS ARCHIVOS
# ---------------------------------------------------------
# 1. Parámetros y argumentos: cómo pasarle datos adentro a una función.
# 2. return: cómo hacer que la función nos devuelva un resultado para guardarlo.
# 3. Funciones combinadas con listas, bucles y condicionales.
# 4. Ejercicios prácticos paso a paso.
