"""
MÉTODOS DE LISTAS (Agregar, quitar y ordenar elementos)

Las listas vienen con herramientas incorporadas (métodos) que se usan
escribiendo: nombre_lista.metodo()
"""

compras = ["pan", "leche", "huevos"]
print("Lista inicial:", compras)


# ---------------------------------------------------------
# 1. AGREGAR ELEMENTOS
# ---------------------------------------------------------

# .append(dato) -> Agrega un elemento AL FINAL de la lista (el más usado)
compras.append("yerba")
print("Después de append:", compras)

# .insert(posicion, dato) -> Mete un elemento en una posición exacta y corre el resto
compras.insert(1, "café")
print("Después de insert en pos 1:", compras)


# ---------------------------------------------------------
# 2. QUITAR ELEMENTOS
# ---------------------------------------------------------

# .remove(valor) -> Busca ese valor y lo borra (si hay repetidos, borra el primero)
compras.remove("leche")
print("Después de remove:", compras)

# .pop() -> Borra el ÚLTIMO elemento (o el índice que le pongas: .pop(0))
eliminado = compras.pop()
print("Se eliminó:", eliminado)
print("Lista actual:", compras)


# ---------------------------------------------------------
# 3. ORDENAR Y CONSULTAR
# ---------------------------------------------------------

puntajes = [45, 10, 88, 32, 95]

# len(lista) -> Dice cuántos elementos tiene la lista
print("Cantidad de puntajes:", len(puntajes))

# .sort() -> Ordena de menor a mayor (o alfabéticamente si son textos)
puntajes.sort()
print("Ordenados de menor a mayor:", puntajes)

# .reverse() -> Da vuelta la lista (la invierte)
puntajes.reverse()
print("De mayor a menor:", puntajes)

# Operador 'in' -> Pregunta si algo está adentro (devuelve True o False)
if 88 in puntajes:
    print("¡El 88 está en la lista!")
