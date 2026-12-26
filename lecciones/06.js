LECCION = {
  titulo: { es: 'Listas', en: 'Lists' },
  secciones: [
    { titulo: { es: 'La mochila del aventurero', en: "The adventurer's backpack" },
      texto: { es: 'Una lista guarda muchos datos en una sola variable. Va entre corchetes, separada por comas. Es ordenada, se puede modificar y puede mezclar tipos.', en: 'A list stores many values in one variable. It goes in square brackets, separated by commas. It keeps order, can be changed and can mix types.' },
      codigo: `frutas = ["manzana", "banana", "naranja"]
mezcla = ["Lucas", 25, True, 1.78]
lista_vacia = []
print(frutas)` },
    { titulo: { es: 'Índices', en: 'Indexes' },
      texto: { es: 'Cada elemento tiene una posición, que empieza en 0. Los índices negativos cuentan desde el final. Con el índice podés leer o cambiar un valor.', en: 'Every item has a position, starting at 0. Negative indexes count from the end. Use the index to read or change a value.' },
      codigo: `equipos = ["River", "Boca", "Racing", "Independiente"]
print(equipos[0])    # River
print(equipos[-1])   # Independiente
equipos[1] = "San Lorenzo"
print(equipos)`,
      dato: { titulo: { es: 'Ojo', en: 'Watch out' }, texto: { es: 'Pedir una posición que no existe da IndexError.', en: "Asking for a position that doesn't exist raises IndexError." } } },
    { titulo: { es: 'Cortes (slicing)', en: 'Slicing' },
      texto: { es: 'lista[inicio:fin] saca un pedazo. Igual que en range(), el fin no se incluye.', en: 'list[start:end] takes a piece. As in range(), the end is not included.' },
      codigo: `numeros = [10, 20, 30, 40, 50, 60]
print(numeros[1:4])   # [20, 30, 40]
print(numeros[:3])    # [10, 20, 30]
print(numeros[3:])    # [40, 50, 60]` },
    { titulo: { es: 'Métodos de listas', en: 'List methods' },
      texto: { es: 'append() agrega al final, insert() en una posición, remove() borra un valor, pop() saca el último, sort() ordena, reverse() invierte, len() cuenta e in pregunta si algo está.', en: 'append() adds at the end, insert() at a position, remove() deletes a value, pop() takes the last one, sort() orders, reverse() flips, len() counts and in checks membership.' },
      codigo: `compras = ["pan", "leche", "huevos"]
compras.append("yerba")
compras.insert(1, "café")
compras.remove("leche")
eliminado = compras.pop()
print(compras, "| salió:", eliminado)

puntajes = [45, 10, 88]
puntajes.sort()
puntajes.reverse()
print(puntajes, len(puntajes), 88 in puntajes)`,
      dato: { titulo: { es: 'Dato curioso', en: 'Fun fact' }, texto: { es: 'Las listas de Python pueden guardar otras listas adentro: una mochila con bolsillos.', en: 'Python lists can hold other lists: a backpack with pockets.' } } },
    { titulo: { es: 'Listas + bucles', en: 'Lists + loops' },
      texto: { es: 'Con for recorrés la lista para sumar o filtrar, y con input() la llenás desde cero.', en: 'Use for to walk a list to add up or filter, and input() to fill it from scratch.' },
      codigo: `notas = [4, 8, 9, 5, 7]
aprobados = []
for nota in notas:
    if nota >= 7:
        aprobados.append(nota)
print("Aprobados:", aprobados)

invitados = []
for i in range(2):
    nombre = input(f"Invitado {i + 1}: ").strip().title()
    invitados.append(nombre)
print(invitados)` }
  ],
  ejemplo: `mochila = ["mapa", "antorcha"]
objeto = input("Encontraste un cofre. ¿Qué guardás? ").strip().lower()
mochila.append(objeto)

for i, cosa in enumerate(mochila, 1):
    print(i, cosa)
print("Objetos:", len(mochila))`,
  desafios: [
    { titulo: { es: 'Desafío 1: índices y métodos', en: 'Challenge 1: indexes and methods' },
      tipo: "codigo",
      consigna: { es: 'Resolvé los ejercicios y ejecutalos para comprobarlos.', en: 'Solve the exercises (instructions are in Spanish) and run them to check.' },
      codigo: `# EJERCICIO 1: antes de ejecutar, escribí al lado de cada print qué va a mostrar.
corredores = ["Max", "Lewis", "Charles", "Lando", "Carlos"]

print(corredores[0])     #
print(corredores[-1])    #
print(corredores[1:3])   #

# EJERCICIO 2: partiendo de la lista vacía:
# 1. Agregá "pasaporte", "cargador" y "auriculares" con .append()
# 2. "pasaporte" queda primero: insertá "llaves" en la posición 1
# 3. Sacá "cargador" con .remove()
# 4. Imprimí la mochila y cuántos objetos quedaron con len()
mochila = []
` },
    { titulo: { es: 'Desafío 2: listas y bucles', en: 'Challenge 2: lists and loops' },
      tipo: "codigo",
      consigna: { es: 'Resolvé los ejercicios y ejecutalos para comprobarlos.', en: 'Solve the exercises (instructions are in Spanish) and run them to check.' },
      codigo: `# Tip: comentá con # los ejercicios que ya hiciste para probar de a uno.

# EJERCICIO 3: pedí el nombre (.strip().title()). Si está en la lista:
# "¡Bienvenido a la fiesta!" Sino: "Lo siento, no estás en la lista."
lista_vip = ["Sofia", "Mateo", "Valentina", "Lucas", "Camila"]


# EJERCICIO 4: guardá en dias_calurosos las temperaturas de 30 o más.
temperaturas = [22, 31, 28, 35, 19, 30, 26]
dias_calurosos = []


# EJERCICIO 5: carrito vacío. Con while True pedí productos y agregalos.
# Con "fin" (en mayúscula o minúscula) cortá y mostrá productos y total.


# EJERCICIO 6: desafío final. Pedí 5 puntajes (int) con for y guardalos
# en puntajes. Ordenalos de mayor a menor y mostrá el ranking,
# el más alto (índice 0) y el más bajo (índice -1).
` }
  ]
};