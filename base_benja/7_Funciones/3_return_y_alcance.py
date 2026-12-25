"""
EL RETURN (Devolver resultados) Y ALCANCE DE VARIABLES

Diferencia clave que confunde al principio:
- print() solo MUESTRA algo en la pantalla (el programa no puede reutilizar ese valor).
- return ENTREGA el resultado hacia afuera para que puedas guardarlo en una variable
  o usarlo en otra cuenta.

Además, cuando Python ejecuta un 'return', la función termina en ese instante.
"""

# ---------------------------------------------------------
# 1. FUNCIÓN CON RETURN
# ---------------------------------------------------------

def sumar(a, b):
    resultado = a + b
    return resultado

# Guardamos lo que nos devuelve la función adentro de una variable
total = sumar(10, 25)
print("La suma dio:", total)

# Como nos devolvió un número real, podemos seguir haciendo cuentas con él:
doble_del_total = total * 2
print("El doble es:", doble_del_total)


# ---------------------------------------------------------
# 2. RETURN CON CONDICIONALES (if / else)
# ---------------------------------------------------------
# Muy común para funciones que validan o toman decisiones.

def es_mayor_de_edad(edad):
    if edad >= 18:
        return True
    else:
        return False

if es_mayor_de_edad(21):
    print("Puede entrar al evento.")
else:
    print("No puede entrar.")


# ---------------------------------------------------------
# 3. ALCANCE DE VARIABLES (Local vs Global)
# ---------------------------------------------------------
# Las variables que creás ADENTRO de una función nacen y mueren ahí adentro.
# No existen afuera de la función.

def prueba():
    mensaje_secreto = "Hola"
    print(mensaje_secreto)

prueba()
# Si acá afuera hicieras: print(mensaje_secreto) -> Daría ERROR (no existe afuera).
