"""
DICCIONARIOS EN LA VIDA REAL: Listas adentro de diccionarios y viceversa

En programas reales (como una tienda online, un juego o una agenda),
los datos vienen combinados. Veamos los 2 patrones más comunes:
"""

# ---------------------------------------------------------
# PATRÓN 1: Una LISTA adentro de un diccionario
# ---------------------------------------------------------
# Ejemplo: la ficha de un alumno con su lista de notas.

alumno = {
    "nombre": "Valentina",
    "curso": "Python Inicial",
    "notas": [8, 9, 10]
}

print("Alumna:", alumno["nombre"])
print("Primera nota:", alumno["notas"][0])   # Entramos al diccionario y luego a la lista

alumno["notas"].append(9)                    # Agregamos una nota nueva a su lista
print("Notas actualizadas:", alumno["notas"])


# ---------------------------------------------------------
# PATRÓN 2: Una LISTA DE DICCIONARIOS (Como una tabla o base de datos)
# ---------------------------------------------------------
# Cada elemento de la lista es un diccionario con la misma estructura.

inventario = [
    {"nombre": "Teclado", "precio": 15000, "stock": 4},
    {"nombre": "Mouse", "precio": 8000, "stock": 10},
    {"nombre": "Monitor", "precio": 120000, "stock": 0}
]

print("
--- Productos con stock disponible ---")
for item in inventario:
    if item["stock"] > 0:
        print(f"{item['nombre']} -> ${item['precio']} (Quedan {item['stock']})")
