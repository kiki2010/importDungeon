"""
EJERCICIOS DINÁMICOS DE DICCIONARIOS

Instrucciones:
1. Leé cada consigna con atención.
2. Completá o escribí el código debajo de cada ejercicio.
3. Ejecutá el archivo para verificar los resultados.
   (Tip: comentá con # los ejercicios que ya terminaste para probar de a uno).
"""

# =========================================================
# PARTE 1: CREAR, LEER Y MODIFICAR DICCIONARIOS
# =========================================================

# ---------------------------------------------------------
# EJERCICIO 1: Ficha de personaje de videojuego
# 1. Creá un diccionario llamado 'personaje' con estas claves y valores:
#    - "nombre": el nombre que quieras
#    - "nivel": 1
#    - "vida": 100
# 2. Subile el "nivel" a 2 (modificando el valor).
# 3. Agregale una clave nueva llamada "arma" con el valor "Espada".
# 4. Imprimí el diccionario completo.
# ---------------------------------------------------------

# Escribí tu código acá abajo:




# ---------------------------------------------------------
# EJERCICIO 2: Traductor rápido (Operador 'in' + input)
# Dado este diccionario de colores en inglés:
# Pedile al usuario un color en español (.strip().lower()).
# Si el color está en el diccionario, imprimí su traducción al inglés.
# Sino, imprimí: "Ese color no está en el diccionario."
# ---------------------------------------------------------

colores = {
    "rojo": "red",
    "azul": "blue",
    "verde": "green",
    "amarillo": "yellow",
    "negro": "black"
}

# Escribí tu código acá abajo:




# =========================================================
# PARTE 2: RECORRIDOS CON BUCLES Y ESTRUCTURAS COMBINADAS
# =========================================================

# ---------------------------------------------------------
# EJERCICIO 3: Boletín de materias (.items() + acumulador)
# Recorré el diccionario 'materias' usando .items().
# 1. Imprimí cada materia y su nota (ej: "Matemática: 8").
# 2. Calculá el promedio general de todas las notas y mostralo al final.
# ---------------------------------------------------------

materias = {
    "Matemática": 8,
    "Historia": 6,
    "Programación": 10,
    "Inglés": 9
}

# Escribí tu código acá abajo:




# ---------------------------------------------------------
# EJERCICIO 4: Armar tu propia agenda de contactos (while + diccionario)
# 1. Creá un diccionario vacío llamado 'agenda = {}'.
# 2. Usá un bucle 'while True' para pedir el nombre del contacto.
# 3. Si escribe "salir", cortá el bucle con 'break'.
# 4. Sino, pedile su número de teléfono y guardalo en el diccionario:
#    agenda[nombre] = telefono
# 5. Al salir, imprimí todos los contactos guardados usando .items().
# ---------------------------------------------------------

# Escribí tu código acá abajo:




# ---------------------------------------------------------
# EJERCICIO 5: Buscador en tienda (Lista de diccionarios - Desafío final)
# Tenés una lista con varios productos.
# Recorré la lista 'productos' con un 'for' e imprimí ÚNICAMENTE
# los productos que cuesten menos de $10.000.
# Formato sugerido: "Oferta: [nombre] a solo $[precio]"
# ---------------------------------------------------------

productos = [
    {"nombre": "Auriculares", "precio": 7500},
    {"nombre": "Silla Gamer", "precio": 95000},
    {"nombre": "Pad Mouse", "precio": 4000},
    {"nombre": "Micrófono", "precio": 22000},
    {"nombre": "Cable HDMI", "precio": 3500}
]

# Escribí tu código acá abajo:
