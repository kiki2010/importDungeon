"""
Instrucciones:
1. Leer cada ejercicio con atención antes de responder.
2. Escribir tus respuestas después del numeral (#).
3. ¡NO EJECUTAR EL CÓDIGO hasta completar todos los ejercicios!
4. Ignorar los errores, al completar los ejercicios desaparecen.
"""

# =========================================================
# PARTE 1: CONDICIONALES NORMALES (if / else / elif)
# =========================================================

# ---------------------------------------------------------
# EJERCICIO 1: 'if' y 'else' básico
# Escribir "Se imprime" o "No se imprime" al lado de cada print
# ---------------------------------------------------------

precio = 500
dinero = 300

if dinero >= precio:
    print("Compra realizada")   #
else:
    print("No te alcanza la plata")   #


# ---------------------------------------------------------
# EJERCICIO 2: 'if', 'elif' y 'else'
# Escribir el texto EXACTO que va a mostrar la consola
# ---------------------------------------------------------

temperatura = 28

if temperatura < 15:
    print("Hace frío, llevá campera")
elif temperatura <= 25:
    print("Está templado, lindo día")
elif temperatura > 25:
    print("Hace calor, salí de remera")
else:
    print("Temperatura inválida")

# Respuesta en consola: 


# ---------------------------------------------------------
# EJERCICIO 3: Orden de las preguntas (¡Ojo con el elif!)
# Recordá que Python frena en el PRIMER bloque que sea True
# ---------------------------------------------------------

puntos = 85

if puntos >= 50:
    print("Nivel Bronce")   #
elif puntos >= 80:
    print("Nivel Plata")   #
elif puntos >= 90:
    print("Nivel Oro")   #


# ---------------------------------------------------------
# EJERCICIO 4: Completar el condicional normal
# Consigna: Si el número es igual a 0, imprimir "Es cero".
# Sino, si es mayor a 0, imprimir "Es positivo".
# Sino, imprimir "Es negativo".
# ---------------------------------------------------------

numero = -4

if ___ == 0:
    print("Es cero")
___ numero > 0:
    print("Es positivo")
___:
    print("Es negativo")


# =========================================================
# PARTE 2: CONDICIONALES ANIDADOS (un 'if' adentro de otro)
# =========================================================

# ---------------------------------------------------------
# EJERCICIO 5: Leer los espacios (indentación)
# Escribir "Se imprime" o "No se imprime" al lado de cada print
# ---------------------------------------------------------

llueve = True
tengo_paraguas = False

if llueve == True:
    print("Agarro abrigo")   #
    
    if tengo_paraguas == True:
        print("Salgo tranquilo")   #
    else:
        print("Me voy a mojar")   #
else:
    print("Salgo de remera")   #


# ---------------------------------------------------------
# EJERCICIO 6: La trampa de la primera puerta
# Escribir el texto EXACTO que va a mostrar la consola
# ---------------------------------------------------------

usuario_correcto = False
clave_correcta = True

if usuario_correcto == True:
    print("Usuario encontrado")
    
    if clave_correcta == True:
        print("Bienvenido al sistema")
    else:
        print("Clave incorrecta")
else:
    print("El usuario no existe")

# Respuesta en consola: 


# ---------------------------------------------------------
# EJERCICIO 7: Completar el condicional anidado
# Consigna: Para sacar el registro de conducir:
# - Si tiene 18 años o más, entra a preguntar si aprobó:
#     - Si aprobó, imprimir: "Registro aprobado"
#     - Sino, imprimir: "Tenés que rendir de nuevo"
# - Si es menor de 18, imprimir: "Todavía sos menor"
# ---------------------------------------------------------

edad = 19
aprobo_examen = True

if ___ >= 18:
    if ___ == True:
        print("Registro aprobado")
    ___:
        print("Tenés que rendir de nuevo")
___:
    print("Todavía sos menor")


# ---------------------------------------------------------
# EJERCICIO 8: Arreglar los espacios (indentación)
# Este código está mal alineado. Corregí los espacios para que
# el segundo 'if' quede ADENTRO del primero.
# ---------------------------------------------------------

nota = 8

if nota >= 4:
print("Aprobaste la materia")
    if nota >= 7:
    print("¡Y promocionaste sin final!")


"AHORA SÍ: Ejecutá el código para comprobar tus respuestas"