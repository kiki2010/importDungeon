LECCION = {
  titulo: { es: 'Condicionales', en: 'Conditionals' },
  secciones: [
    { titulo: { es: 'Tomar decisiones', en: 'Making decisions' },
      texto: { es: 'Los condicionales permiten que el programa ejecute un bloque u otro según si una condición es verdadera o falsa. Las preguntas se hacen con operadores comparativos y lógicos.', en: 'Conditionals let the program run one block or another depending on whether a condition is true or false. Questions use comparison and logical operators.' },
      codigo: `a = 20
if a == 20:
    print('Correcto, es 20')` },
    { titulo: { es: 'if, elif, else', en: 'if, elif, else' },
      texto: { es: "if significa 'si', elif 'si no, y si...' y else 'si no'. elif y else son opcionales. Lo que va adentro se escribe con un espacio a la izquierda (tecla TAB).", en: 'if asks the first question, elif asks another one if the previous was False, and else covers the rest. elif and else are optional. The inner block is indented (TAB key).' },
      codigo: `if 19 > 1:
    print('Es mayor')
elif 19 == 1:
    print('es igual')
else:
    print('es menor')`,
      dato: { titulo: { es: 'Ojo', en: 'Watch out' }, texto: { es: 'Python entra en el primer bloque verdadero y saltea el resto.', en: 'Python enters the first true block and skips the rest.' } } },
    { titulo: { es: 'Condicionales anidados', en: 'Nested conditionals' },
      texto: { es: 'Un if adentro de otro: si la primera respuesta es True, se hace una segunda pregunta. Es una caja adentro de otra, y los espacios indican qué va en cada una.', en: 'An if inside another: if the first answer is True, a second question is asked. A box inside a box, and indentation shows what goes in each.' },
      codigo: `edad = 20
tiene_entrada_vip = False

if edad >= 18:
    print("Pasás la primera puerta.")
    if tiene_entrada_vip == True:
        print("¡Bienvenido a la zona VIP!")
    else:
        print("Entrás, pero no a la zona VIP.")
else:
    print("No podés pasar, sos menor de edad.")`,
      dato: { titulo: { es: 'La puerta del calabozo', en: 'The dungeon door' }, texto: { es: 'Sin pasar la primera puerta, la llave de la segunda no sirve: ni se revisa.', en: "If you can't get past the first door, the key to the second is never even checked." } } },
    { titulo: { es: 'Tip pro: and', en: 'Pro tip: and' },
      texto: { es: 'Si no necesitás respuestas separadas en el medio, dos if anidados se pueden resumir con and.', en: "If you don't need separate answers in between, two nested ifs can be merged with and." },
      codigo: `if edad >= 18 and tiene_entrada_vip:
    print("Entrás directo al VIP")
else:
    print("Te falta la edad o la entrada")` }
  ],
  ejemplo: `numero = 10

if numero > 0:
    print("El número es positivo")
    if numero % 2 == 0:
        print("Además, es un número PAR")
    else:
        print("Además, es un número IMPAR")
elif numero < 0:
    print("El número es negativo")
else:
    print("El número es cero")`,
  desafio: {
    tipo: "completar",
    consigna: { es: 'Respondé sin ejecutar, completá los ___ y arreglá los espacios. Cuando Revisar dé todo bien, aparece Ejecutar.', en: "Answer without running (in Spanish: Se imprime = it prints, No se imprime = it doesn't), fill in the ___ and fix the indentation. Run appears once Check says everything is right." },
    codigo: `# EJERCICIO 1: completá con Se imprime / No se imprime
precio = 500
dinero = 300

if dinero >= precio:
    print("Compra realizada")   #
else:
    print("No te alcanza la plata")   #

# EJERCICIO 2: escribí el texto exacto de la consola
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

# EJERCICIO 3: Se imprime / No se imprime (¡ojo con el elif!)
puntos = 85

if puntos >= 50:
    print("Nivel Bronce")   #
elif puntos >= 80:
    print("Nivel Plata")   #
elif puntos >= 90:
    print("Nivel Oro")   #

# EJERCICIO 4: completá los huecos ___
# Si es 0: "Es cero". Si es mayor a 0: "Es positivo". Sino: "Es negativo".
numero = -4

if ___ == 0:
    print("Es cero")
___ numero > 0:
    print("Es positivo")
___:
    print("Es negativo")

# EJERCICIO 5: Se imprime / No se imprime (mirá los espacios)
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

# EJERCICIO 6: escribí el texto exacto de la consola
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

# EJERCICIO 7: completá los huecos ___
# Con 18 o más se pregunta si aprobó. Menor de 18: todavía no puede.
edad = 19
aprobo_examen = True

if ___ >= 18:
    if ___ == True:
        print("Registro aprobado")
    ___:
        print("Tenés que rendir de nuevo")
___:
    print("Todavía sos menor")

# EJERCICIO 8: corregí los espacios (el segundo if va ADENTRO del primero)
nota = 8

if nota >= 4:
print("Aprobaste la materia")
    if nota >= 7:
    print("¡Y promocionaste sin final!")
`,
    solucion: `# EJERCICIO 1: completá con Se imprime / No se imprime
precio = 500
dinero = 300

if dinero >= precio:
    print("Compra realizada")   # No se imprime
else:
    print("No te alcanza la plata")   # Se imprime

# EJERCICIO 2: escribí el texto exacto de la consola
temperatura = 28

if temperatura < 15:
    print("Hace frío, llevá campera")
elif temperatura <= 25:
    print("Está templado, lindo día")
elif temperatura > 25:
    print("Hace calor, salí de remera")
else:
    print("Temperatura inválida")

# Respuesta en consola: Hace calor, salí de remera

# EJERCICIO 3: Se imprime / No se imprime (¡ojo con el elif!)
puntos = 85

if puntos >= 50:
    print("Nivel Bronce")   # Se imprime
elif puntos >= 80:
    print("Nivel Plata")   # No se imprime
elif puntos >= 90:
    print("Nivel Oro")   # No se imprime

# EJERCICIO 4: completá los huecos ___
# Si es 0: "Es cero". Si es mayor a 0: "Es positivo". Sino: "Es negativo".
numero = -4

if numero == 0:
    print("Es cero")
elif numero > 0:
    print("Es positivo")
else:
    print("Es negativo")

# EJERCICIO 5: Se imprime / No se imprime (mirá los espacios)
llueve = True
tengo_paraguas = False

if llueve == True:
    print("Agarro abrigo")   # Se imprime
    if tengo_paraguas == True:
        print("Salgo tranquilo")   # No se imprime
    else:
        print("Me voy a mojar")   # Se imprime
else:
    print("Salgo de remera")   # No se imprime

# EJERCICIO 6: escribí el texto exacto de la consola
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

# Respuesta en consola: El usuario no existe

# EJERCICIO 7: completá los huecos ___
# Con 18 o más se pregunta si aprobó. Menor de 18: todavía no puede.
edad = 19
aprobo_examen = True

if edad >= 18:
    if aprobo_examen == True:
        print("Registro aprobado")
    else:
        print("Tenés que rendir de nuevo")
else:
    print("Todavía sos menor")

# EJERCICIO 8: corregí los espacios (el segundo if va ADENTRO del primero)
nota = 8

if nota >= 4:
    print("Aprobaste la materia")
    if nota >= 7:
        print("¡Y promocionaste sin final!")
`
  }
};