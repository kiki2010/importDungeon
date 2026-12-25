"""
RECORRER DICCIONARIOS CON 'for' Y MÉTODOS ÚTILES

Al igual que con las listas, podemos revisar todo el contenido
de un diccionario automáticamente usando un bucle 'for'.
"""

precios = {
    "cafe": 2500,
    "medialuna": 1200,
    "tostado": 4800,
    "jugo": 2000
}


# ---------------------------------------------------------
# 1. RECORRER SOLO LAS CLAVES -> .keys()
# ---------------------------------------------------------

print("--- Productos disponibles ---")
for producto in precios.keys():
    print("-", producto)


# ---------------------------------------------------------
# 2. RECORRER SOLO LOS VALORES -> .values()
# ---------------------------------------------------------

total = 0
for valor in precios.values():
    total += valor

print("Si comprás uno de cada cosa gastás: $", total)


# ---------------------------------------------------------
# 3. RECORRER CLAVE Y VALOR AL MISMO TIEMPO -> .items() (El más usado)
# ---------------------------------------------------------

print("
--- Menú completo ---")
for producto, precio in precios.items():
    print(f"{producto.capitalize()}: ${precio}")


# ---------------------------------------------------------
# 4. PREGUNTAR SI UNA CLAVE EXISTE -> Operador 'in'
# ---------------------------------------------------------
# OJO: 'in' busca en las CLAVES, no en los valores.

pedido = input("
¿Qué querés pedir? ").strip().lower()

if pedido in precios:
    print(f"El {pedido} sale ${precios[pedido]}")
else:
    print("No tenemos ese producto en el menú.")
