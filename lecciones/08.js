LECCION = {
 titulo: {"es": "Diccionarios", "en": "Dictionaries"},
 secciones: [
  { titulo: {"es": "Clave y valor", "en": "Key and value"},
    texto: {"es": "Un diccionario guarda parejas clave: valor entre llaves. Se busca por la etiqueta y las claves no se repiten.", "en": "A dictionary stores key: value pairs in braces. You look things up by label, and keys don't repeat."},
    codigo: `persona = {"nombre": "Lucas", "edad": 25}
print(persona["nombre"])`,
    dato: { titulo: {"es": "Dato curioso", "en": "Fun fact"}, texto: {"es": "Funciona como un diccionario real: buscás una palabra y te da su significado.", "en": "It works like a real dictionary: look up a word, get its meaning."} } },
  { titulo: {"es": "Leer, cambiar y borrar", "en": "Read, change and delete"},
    texto: {"es": ".get() evita el error si la clave no existe. Asignar modifica o crea, y del borra.", "en": ".get() avoids an error if the key is missing. Assigning updates or creates, and del removes."},
    codigo: `auto = {"marca": "Toyota", "anio": 2020}
print(auto.get("precio", "No informado"))
auto["color"] = "Negro"
del auto["anio"]
print(auto)` },
  { titulo: {"es": "Recorrer", "en": "Looping"},
    texto: {"es": ".keys() da las claves, .values() los valores y .items() ambos. in busca en las claves.", "en": ".keys() gives keys, .values() values and .items() both. in searches the keys."},
    codigo: `precios = {"cafe": 2500, "jugo": 2000}
for producto, precio in precios.items():
    print(producto.capitalize(), "$", precio)
print("cafe" in precios, sum(precios.values()))` },
  { titulo: {"es": "Listas y diccionarios", "en": "Lists and dictionaries"},
    texto: {"es": "Un diccionario puede tener listas, y una lista de diccionarios funciona como una tabla.", "en": "A dictionary can hold lists, and a list of dictionaries works like a table."},
    codigo: `inventario = [
    {"nombre": "Mouse", "stock": 10},
    {"nombre": "Monitor", "stock": 0}
]
for item in inventario:
    if item["stock"] > 0:
        print(item["nombre"])` }
 ],
 ejemplo: `heroe = {"nombre": "Ada", "vida": 100, "objetos": ["mapa"]}
heroe["vida"] -= 20
heroe["objetos"].append("llave")
for clave, valor in heroe.items():
    print(clave, "->", valor)`,
 desafios: [
  { titulo: {"es": "Desafío 1: crear y leer", "en": "Challenge 1: create and read"}, tipo: "codigo", consigna: {"es": "Resolvé y ejecutá para comprobar. Podés comentar con # lo que ya hiciste.", "en": "Solve and run to check (instructions are in Spanish). Comment out with # what you've finished."},
    codigo: `# EJERCICIO 1: creá 'personaje' con "nombre", "nivel": 1 y "vida": 100.
# Subí el nivel a 2, agregá "arma": "Espada" e imprimilo.


# EJERCICIO 2: pedí un color en español (.strip().lower()) y mostrá su traducción
# o "Ese color no está en el diccionario."
colores = {"rojo": "red", "azul": "blue", "verde": "green",
           "amarillo": "yellow", "negro": "black"}
` },
  { titulo: {"es": "Desafío 2: recorridos", "en": "Challenge 2: looping"}, tipo: "codigo", consigna: {"es": "Resolvé y ejecutá para comprobar. Podés comentar con # lo que ya hiciste.", "en": "Solve and run to check (instructions are in Spanish). Comment out with # what you've finished."},
    codigo: `# EJERCICIO 3: con .items() imprimí cada materia y nota, y el promedio.
materias = {"Matemática": 8, "Historia": 6, "Programación": 10, "Inglés": 9}


# EJERCICIO 4: agenda = {}. Con while True pedí nombre y teléfono hasta "salir".
# Después mostrá los contactos con .items().


# EJERCICIO 5: imprimí solo los que cuestan menos de 10000:
# "Oferta: [nombre] a solo $[precio]"
productos = [
    {"nombre": "Auriculares", "precio": 7500},
    {"nombre": "Silla Gamer", "precio": 95000},
    {"nombre": "Pad Mouse", "precio": 4000},
    {"nombre": "Micrófono", "precio": 22000},
    {"nombre": "Cable HDMI", "precio": 3500}
]
` }
 ]
};