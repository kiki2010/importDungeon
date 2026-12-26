LECCION = {
  titulo: { es: "Operadores", en: "Operators" },
  secciones: [
    { titulo: { es: "Preguntas de sí o no", en: "Yes or no questions" },
      texto: { es: "Son preguntas que le hacemos al programa, y responde True (verdadero) o False (falso). Hay 2 tipos: operadores comparativos y operadores lógicos.",
               en: "They are questions we ask the program, and it answers True or False. There are 2 types: comparison operators and logical operators." },
      codigo: `print(4 < 8)    # True
print(4 > 8)    # False`,
      dato: { titulo: { es: "Dato curioso", en: "Fun fact" },
        texto: { es: "Los booleanos se llaman así por George Boole, un matemático del siglo XIX.", en: "Booleans are named after George Boole, a 19th century mathematician." } } },
    { titulo: { es: "Operadores comparativos", en: "Comparison operators" },
      texto: { es: "Comparan dos valores: menor (<), mayor (>), igual (==), menor o igual (<=), mayor o igual (>=) y distinto (!=).",
               en: "They compare two values: less than (<), greater than (>), equal (==), less or equal (<=), greater or equal (>=) and not equal (!=)." },
      codigo: `print(4 < 8)     # True
print(4 > 8)     # False
print(4 == 8)    # False
print(4 <= 8)    # True
print(4 >= 8)    # False
print(4 != 8)    # True`,
      dato: { titulo: { es: "Trampa del calabozo", en: "Dungeon trap" },
        texto: { es: "Un solo = guarda un valor. Dos == preguntan si son iguales.", en: "A single = stores a value. Double == asks whether two things are equal." } } },
    { titulo: { es: "Comparar strings", en: "Comparing strings" },
      texto: { es: "Los textos se comparan letra por letra, según el orden de cada carácter. Las minúsculas valen más que las mayúsculas.",
               en: "Strings are compared letter by letter, using each character's order. Lowercase letters are greater than uppercase ones." },
      codigo: `print("hola" > "mundo")   # False: h está antes que m
print("hola" > "Hola")    # True: h vale más que H` },
    { titulo: { es: "Operadores lógicos", en: "Logical operators" },
      texto: { es: "and: es True solo si las dos partes son True. or: es True si al menos una lo es. not: da vuelta el resultado.",
               en: "and: True only if both sides are True. or: True if at least one is. not: flips the result." },
      codigo: `print(4 < 5 and 7 > 9)   # False
print(4 < 5 or 7 > 9)    # True
print(not (4 > 6))       # True` }
  ],
  ejemplo: `nivel = 7
tiene_llave = False

print('Puede entrar:', nivel >= 5 and tiene_llave)
print('Puede mirar:', nivel >= 5 or tiene_llave)
print('Le falta la llave:', not tiene_llave)`,
  desafio: {
    tipo: "comentarios",
    consigna: { es: "Sin ejecutar nada: escribí True o False después de cada #. Conviene hacerlo primero en una hoja, resolviendo los paréntesis más chicos.",
                en: "Without running anything: write True or False after each #. Try it on paper first, solving the innermost brackets." },
    codigo: `print((not(7 != 7) and 6 > 5) and ("rozar" < "rotar" or not(3 == 5)))   #

print((not(4 == 4) or 10 >= 8) and ("casa" < "caso" and not(2 != 3)))   #

print(not(5 < 3 or 9 == 9) or ("azul" > "alma" and 7 <= 7))   #

print((8 != 8 and "Python" < "python") or (not(15 > 20) and "sol" == "sol"))   #

print(not(not(3 > 1) and "dato" >= "datos") and (4 * 2 == 8 or 1 < 0))   #`,
    respuestas: [["True"], ["False"], ["True"], ["True"], ["True"]]
  }
};