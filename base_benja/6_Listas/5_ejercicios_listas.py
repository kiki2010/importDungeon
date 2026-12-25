"""
EJERCICIOS DINÁMICOS DE LISTAS

Instrucciones:
1. Leé cada consigna con atención.
2. Completá o escribí el código debajo de cada ejercicio.
3. Ejecutá el archivo para comprobar los resultados.
   (Tip: comentá con # los ejercicios que ya terminaste para probar de a uno).
"""

# =========================================================
# PARTE 1: ÍNDICES Y MANIPULACIÓN BÁSICA
# =========================================================

# ---------------------------------------------------------
# EJERCICIO 1: El podio de la carrera (Predecir antes de ejecutar)
# Sin correr el código todavía, escribí al lado de cada print qué va a mostrar.
# Después ejecutalo para ver si acertaste.
# ---------------------------------------------------------

corredores = ["Max", "Lewis", "Charles", "Lando", "Carlos"]

print(corredores[0])     #
print(corredores[-1])    #
print(corredores[1:3])   #


# ---------------------------------------------------------
# EJERCICIO 2: Armar tu mochila de viaje (Métodos básicos)
# Partiendo de esta lista vacía:
# 1. Agregá "pasaporte", "cargador" y "auriculares" usando .append()
# 2. Te acordaste que "pasaporte" tiene que ir primero de todo, pero
#    ahora insertá "llaves" en la posición 1 usando .insert()
# 3. Sacá "cargador" usando .remove()
# 4. Imprimí la mochila final y cuántos objetos quedaron usando len().
# ---------------------------------------------------------

mochila = []

# Escribí tu código acá abajo:




# =========================================================
# PARTE 2: LISTAS + BUCLES + INPUT (Ejercicios dinámicos)
# =========================================================

# ---------------------------------------------------------
# EJERCICIO 3: Buscador de invitados (Operador 'in' + input)
# Tenés una lista VIP. Pedile al usuario su nombre (usá .strip().title()).
# Si el nombre está en la lista VIP, imprimí: "¡Bienvenido a la fiesta!"
# Sino, imprimí: "Lo siento, no estás en la lista."
# ---------------------------------------------------------

lista_vip = ["Sofia", "Mateo", "Valentina", "Lucas", "Camila"]

# Escribí tu código acá abajo:




# ---------------------------------------------------------
# EJERCICIO 4: Filtro de temperaturas altas (for + if + append)
# Recorré la lista 'temperaturas' con un bucle 'for'.
# Guardá en la lista vacía 'dias_calurosos' únicamente las temperaturas
# que sean mayores o iguales a 30 grados.
# Al final imprimí 'dias_calurosos'.
# ---------------------------------------------------------

temperaturas = [22, 31, 28, 35, 19, 30, 26]
dias_calurosos = []

# Escribí tu código acá abajo:




# ---------------------------------------------------------
# EJERCICIO 5: Carrito de compras interactivo (while + listas)
# 1. Creá una lista vacía llamada 'carrito'.
# 2. Usá un bucle 'while True' para pedirle al usuario productos con input().
# 3. Si el usuario escribe "fin" (en mayúscula o minúscula), cortá el bucle con 'break'.
# 4. Si escribe cualquier otra cosa, agregala al 'carrito' con .append().
# 5. Al salir del bucle, mostrale todos los productos que cargó y el total de ítems.
# ---------------------------------------------------------

# Escribí tu código acá abajo:




# ---------------------------------------------------------
# EJERCICIO 6: Ranking de puntajes (Desafío final)
# 1. Pedile al usuario que ingrese 5 puntajes de un juego usando un 'for'
#    y guardalos en una lista llamada 'puntajes' (convertilos a int).
# 2. Ordená la lista de mayor a menor (usá .sort() y .reverse()).
# 3. Imprimí:
#    - El ranking completo
#    - El puntaje más alto (índice 0)
#    - El puntaje más bajo (índice -1)
# ---------------------------------------------------------

# Escribí tu código acá abajo:
