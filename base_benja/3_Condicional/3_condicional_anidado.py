"""
CONDICIONALES ANIDADOS (un 'if' adentro de otro 'if')

La idea es simple: es hacer una pregunta, y si la respuesta es True,
entrar a hacer una SEGUNDA pregunta más específica.

OJO CON LA INDENTACIÓN (los espacios a la izquierda):
En Python, los espacios indican qué código pertenece a qué bloque.
Es como una caja adentro de otra caja.
"""

# ---------------------------------------------------------
# EJEMPLO 1: El filtro de entrada (la analogía más fácil)
# ---------------------------------------------------------
# Imaginemos que queremos entrar a un boliche / evento VIP.
# Primero te piden la edad en la puerta, y recién si pasás,
# adentro te piden la entrada VIP.

edad = 20
tiene_entrada_vip = False

if edad >= 18:
    # Todo lo que tiene 4 espacios está ADENTRO del primer 'if'
    print("1. Pasás la primera puerta: sos mayor de edad.")
    
    # Ahora hacemos la segunda pregunta (anidada)
    if tiene_entrada_vip == True:
        # Todo lo que tiene 8 espacios está ADENTRO del segundo 'if'
        print("2. ¡Bienvenido a la zona VIP!")
    else:
        # Este 'else' responde SOLO a la pregunta de la entrada VIP
        print("2. Podés entrar al lugar, pero no a la zona VIP.")

else:
    # Este 'else' responde a la primera pregunta (la de la edad).
    # Si es menor, nunca llega a preguntar por la entrada VIP.
    print("No podés pasar, sos menor de edad.")


"""
¿Qué pasa si cambiás 'edad = 15' y 'tiene_entrada_vip = True'?
Aunque tenga entrada VIP, como la primera condición (edad >= 18) es False,
salta directo al último 'else' y ni siquiera revisa lo que hay adentro.
"""

# EJEMPLO 2: El mismo ejemplo con números (como tu guía)

numero = 10

if numero > 0:
    print("El número es positivo")
    
    # Como ya sabemos que es positivo, preguntamos si es par o impar
    # (El operador % nos da el resto de dividir por 2)
    if numero % 2 == 0:
        print("Además, es un número PAR")
    else:
        print("Además, es un número IMPAR")
        
elif numero < 0:
    print("El número es negativo")
else:
    print("El número es cero")


 
# BONUS: ¿Cuándo usar anidados vs 'and'? (Tip pro)

"""
A veces, un condicional anidado se puede resumir usando 'and'
si no necesitás dar respuestas separadas en el medio:
"""

if edad >= 18 and tiene_entrada_vip == True:
    print("Entrás directo al VIP")
else:
    print("Te falta la edad o la entrada")