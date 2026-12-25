"""
Instrucciones:
1. Leé cada consigna con atención.
2. Completá o escribí el código debajo de cada ejercicio.
3. Probá ejecutar el archivo para verificar que funcione como se pide.
   (Tip: podés comentar con # los ejercicios que ya hiciste para probar de a uno).
"""

# =========================================================
# PARTE 1: INPUT BÁSICO Y CONVERSIÓN DE TIPOS
# =========================================================

# ---------------------------------------------------------
# EJERCICIO 1: Saludo personalizado
# Pedile al usuario su ciudad favorita y luego imprimí:
# "Me encantaría viajar a [ciudad]"
# ---------------------------------------------------------

# Escribí tu código acá abajo:




# ---------------------------------------------------------
# EJERCICIO 2: Arreglar el error de tipo
# Este código intenta sumar 10 al número que ingresa el usuario,
# pero tira error porque falta convertir el dato. Corregilo.
# ---------------------------------------------------------

numero = input("Ingresá un número: ")
resultado = numero + 10
print("El resultado es:", resultado)


# ---------------------------------------------------------
# EJERCICIO 3: Calculadora de propina
# Pedile al usuario el total de la cuenta de un restaurante (puede tener decimales).
# Calculá el 10% de propina (total * 0.10) y mostrale cuánto tiene que dejar.
# ---------------------------------------------------------

# Escribí tu código acá abajo:




# =========================================================
# PARTE 2: INPUT + CONDICIONALES Y LIMPIEZA DE TEXTO
# =========================================================

# ---------------------------------------------------------
# EJERCICIO 4: Filtro de entrada al cine
# Pedile al usuario su edad (número entero).
# - Si tiene 13 años o más, imprimir: "Podés ver la película"
# - Si tiene menos de 13, imprimir: "No tenés la edad suficiente"
# ---------------------------------------------------------

# Escribí tu código acá abajo:




# ---------------------------------------------------------
# EJERCICIO 5: Validar respuesta sin importar mayúsculas o espacios
# Completá los espacios en blanco (___) para que el código acepte
# "verde", "VERDE", "  Verde  ", etc.
# ---------------------------------------------------------

color = input("¿De qué color es el pasto? ").___().___()

if color == "verde":
    print("¡Correcto!")
else:
    print("Incorrecto, era verde.")


# ---------------------------------------------------------
# EJERCICIO 6: Mini sistema de registro (Desafío final)
# 1. Pedí un nombre de usuario y sacale los espacios de los costados.
# 2. Pedí una contraseña.
# 3. Si la contraseña tiene 8 caracteres o más (usá len), imprimí:
#    "Cuenta creada con éxito para [usuario]"
# 4. Sino, imprimí:
#    "La contraseña debe tener al menos 8 caracteres"
# ---------------------------------------------------------

# Escribí tu código acá abajo:



