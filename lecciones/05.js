LECCION = {
  titulo: { es: 'Bucles', en: 'Loops' },
  secciones: [
    { titulo: { es: 'Repetir sin copiar', en: 'Repeat without copying' },
      texto: { es: 'Los bucles (loops) repiten un bloque de código. while repite mientras se cumpla una condición (cuando no sabés cuántas vueltas serán). for repite una cantidad conocida o recorre elementos.', en: "Loops repeat a block of code. while repeats as long as a condition holds (when you don't know how many rounds). for repeats a known number of times or walks through items." },
      codigo: `contador = 1
while contador <= 3:
    print("while:", contador)
    contador = contador + 1

for numero in range(1, 4):
    print("for:", numero)` },
    { titulo: { es: 'while y el contador', en: 'while and the counter' },
      texto: { es: 'while es como un if que, al terminar, vuelve a preguntar. Una variable tiene que cambiar en cada vuelta para que la condición llegue a ser False.', en: 'while is like an if that asks again after finishing. A variable must change each round so the condition eventually becomes False.' },
      codigo: `segundos = 5
while segundos > 0:
    print("Despegue en:", segundos)
    segundos -= 1   # igual que segundos = segundos - 1
print("¡Despegue!")`,
      dato: { titulo: { es: 'El pozo sin fondo', en: 'The bottomless pit' }, texto: { es: 'Si la condición nunca es False, el bucle es infinito. Acá se frena con Detener; en una consola, con Ctrl + C.', en: 'If the condition is never False, the loop is infinite. Here, press Stop; in a console, Ctrl + C.' } } },
    { titulo: { es: 'while con input', en: 'while with input' },
      texto: { es: 'Sirve para repetir una pregunta hasta que la respuesta sea válida, para acumular valores y para hacer menús.', en: 'Use it to repeat a question until the answer is valid, to add up values and to build menus.' },
      codigo: `total = 0
precio = float(input("Precio (0 para terminar): $"))
while precio != 0:
    total = total + precio
    precio = float(input("Otro precio (0 para terminar): $"))
print("Total: $", total)` },
    { titulo: { es: 'break, continue y while True', en: 'break, continue and while True' },
      texto: { es: 'break corta el bucle de golpe. continue saltea el resto de la vuelta. Con while True el bucle sigue hasta que un break lo corte.', en: 'break exits the loop at once. continue skips the rest of the round. while True keeps looping until a break.' },
      codigo: `numero = 0
while True:
    numero += 1
    if numero == 3:
        continue
    if numero > 5:
        break
    print("Número:", numero)` },
    { titulo: { es: 'for y range()', en: 'for and range()' },
      texto: { es: 'range(5) da 0, 1, 2, 3, 4. range(1, 6) va del 1 al 5: el final nunca se incluye. El tercer número es el paso. La variable del bucle suele llamarse i.', en: 'range(5) gives 0 to 4. range(1, 6) goes from 1 to 5: the end is never included. The third number is the step. The loop variable is often called i.' },
      codigo: `for i in range(5):
    print("Vuelta:", i)

for par in range(0, 11, 2):
    print("Par:", par)`,
      dato: { titulo: { es: 'Dato curioso', en: 'Fun fact' }, texto: { es: "La i viene de 'índice', una costumbre heredada de las matemáticas.", en: "The i stands for 'index', a habit inherited from mathematics." } } },
    { titulo: { es: 'Recorrer textos y acumular', en: 'Walking through text and adding up' },
      texto: { es: 'for también recorre una palabra letra por letra, y se combina con if para contar o sumar.', en: 'for can also walk through a word letter by letter, and works with if to count or add.' },
      codigo: `frase = input("Escribí una frase: ").lower()
contador_a = 0
for letra in frase:
    if letra == "a":
        contador_a += 1
print("La letra 'a' aparece", contador_a, "veces.")` },
    { titulo: { es: 'break, continue y enumerate', en: 'break, continue and enumerate' },
      texto: { es: 'break y continue también funcionan en for. enumerate() da la posición y el elemento a la vez.', en: 'break and continue work in for too. enumerate() gives position and item at once.' },
      codigo: `for posicion, letra in enumerate("ANA"):
    print("Posición", posicion, "->", letra)` }
  ],
  ejemplo: `energia = 3
while energia > 0:
    print("Explorando... energía:", energia)
    energia -= 1

for sala in range(1, 4):
    print("Entraste a la sala", sala)`,
  desafios: [
    { titulo: { es: 'Desafío 1: while', en: 'Challenge 1: while' },
      tipo: "codigo",
      consigna: { es: 'Resolvé los ejercicios y ejecutalos para comprobarlos.', en: 'Solve the exercises (instructions are in Spanish) and run them to check.' },
      codigo: `# Tip: comentá con # los ejercicios que ya hiciste para probar de a uno.

# EJERCICIO 1: con while, imprimí del 1 al 10.


# EJERCICIO 2: completá para imprimir los pares del 2 al 20.
num = 2
while num ___ 20:
    print(num)
    num = num + ___

# EJERCICIO 3: cuenta regresiva del 10 al 1 y al final "¡Despegue!"


# EJERCICIO 4: pedí un número mayor a 0. Mientras sea menor o igual a 0,
# pedilo con "Error, tiene que ser mayor a 0: ". Al final: "¡Número aceptado!"


# EJERCICIO 5: puntos_totales = 0. Pedí puntos hasta que escriban -1
# y mostrá el total acumulado.


# EJERCICIO 6: desafío final. Guardá un número secreto y, con while True,
# pedí que lo adivinen. Si acierta: "¡Ganaste!" y break.
# Si no: "Es más alto" o "Es más bajo".
` },
    { titulo: { es: 'Desafío 2: for', en: 'Challenge 2: for' },
      tipo: "codigo",
      consigna: { es: 'Resolvé los ejercicios y ejecutalos para comprobarlos.', en: 'Solve the exercises (instructions are in Spanish) and run them to check.' },
      codigo: `# Tip: comentá con # los ejercicios que ya hiciste para probar de a uno.

# EJERCICIO 1: imprimí "Estoy aprendiendo Python" 5 veces con for y range().


# EJERCICIO 2: completá para imprimir del 1 al 10.
for numero in range(___, ___):
    print(numero)

# EJERCICIO 3: con range(inicio, fin, paso), imprimí 5, 10, 15... 50.


# EJERCICIO 4: pedí una palabra e imprimí cada letra en una línea.


# EJERCICIO 5: pedí una palabra, pasala a minúsculas y contá las vocales.
# Imprimí "La palabra tiene [cantidad] vocales". Tip: if letra in "aeiou":


# EJERCICIO 6: desafío final. total_gastado = 0. Con un for de 5 vueltas
# (lunes a viernes) pedí el gasto del día (float), sumalo y mostrá el total.
` }
  ]
};