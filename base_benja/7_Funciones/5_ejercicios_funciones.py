"""
EJERCICIOS DE FUNCIONES

Instrucciones:
1. Leé cada consigna con atención.
2. Completá o escribí el código debajo de cada ejercicio.
3. Ejecutá el archivo para verificar que funcione como se pide.
   (Tip: comentá con # los ejercicios que ya terminaste para probar de a uno).
"""

# =========================================================
# PARTE 1: DEFINIR, LLAMAR Y PASAR PARÁMETROS
# =========================================================

# ---------------------------------------------------------
# EJERCICIO 1: Tu primera función
# Creá una función llamada 'mostrar_reglas' que imprima 3 reglas
# de un juego inventado por vos.
# Después, llamala 2 veces seguidas para comprobar que funciona.
# ---------------------------------------------------------

# Escribí tu código acá abajo:




# ---------------------------------------------------------
# EJERCICIO 2: Calculadora de área (Parámetros)
# Creá una función llamada 'area_rectangulo(base, altura)' que calcule
# base * altura e imprima: "El área es: [resultado]".
# Probala llamándola con distintos valores (ej: 5 y 10, 3 y 4).
# ---------------------------------------------------------

# Escribí tu código acá abajo:




# =========================================================
# PARTE 2: USANDO RETURN Y COMBINANDO CON LO APRENDIDO
# =========================================================

# ---------------------------------------------------------
# EJERCICIO 3: Conversor de dólares a pesos (return)
# Completá los espacios (___) para que la función devuelva el monto en pesos
# y puedas guardarlo en una variable.
# ---------------------------------------------------------

___ convertir_a_pesos(dolares, cotizacion):
    pesos = dolares * cotizacion
    ___ pesos

total_pesos = convertir_a_pesos(50, 1200)
print("Tenés $", total_pesos)


# ---------------------------------------------------------
# EJERCICIO 4: Clasificador de clima (return + if/elif/else)
# Creá una función llamada 'estado_clima(temperatura)' que:
# - Si temperatura < 15 -> devuelva (return) "Frío"
# - Si temperatura <= 25 -> devuelva "Templado"
# - Si temperatura > 25 -> devuelva "Caluroso"
# Pedile una temperatura al usuario con input(), pasala a la función
# e imprimí el resultado que te devolvió.
# ---------------------------------------------------------

# Escribí tu código acá abajo:




# ---------------------------------------------------------
# EJERCICIO 5: Buscador del número más grande (Funciones + Listas)
# Creá una función llamada 'buscar_mayor(lista_numeros)' que reciba
# una lista, la recorra con un 'for' y devuelva (return) el número más grande.
# (Tip: creá una variable 'mayor = lista_numeros[0]' y comparala con cada número).
# Probala con la lista: [14, 52, 8, 91, 33]
# ---------------------------------------------------------

# Escribí tu código acá abajo:




# ---------------------------------------------------------
# EJERCICIO 6: Mini cajero automático (Desafío final)
# 1. Creá una función 'depositar(saldo_actual, monto)' que sume el monto
#    al saldo y devuelva el nuevo saldo.
# 2. Creá una función 'retirar(saldo_actual, monto)':
#    - Si monto <= saldo_actual, resta el monto y devuelve el nuevo saldo.
#    - Si no alcanza, imprime "Saldo insuficiente" y devuelve el saldo sin cambios.
# 3. Probá ambas funciones partiendo de 'saldo = 10000' y mostrá cómo queda
#    el saldo después de un depósito y un retiro.
# ---------------------------------------------------------

# Escribí tu código acá abajo:
