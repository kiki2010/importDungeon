"""
PARÁMETROS Y ARGUMENTOS (Pasarle datos a una función)

Una función que siempre hace exactamente lo mismo es útil, pero una función
que recibe datos distintos cada vez que la llamás es muchísimo más poderosa.
"""

# ---------------------------------------------------------
# 1. UN PARÁMETRO (Una entrada de datos)
# ---------------------------------------------------------
# 'nombre' es un PARÁMETRO: una variable vacía que espera recibir un valor
# cuando alguien llame a la función.

def saludar_persona(nombre):
    print("¡Hola,", nombre + "! Qué bueno verte.")

# Al llamarla, le pasamos el ARGUMENTO (el dato real):
saludar_persona("Lucas")
saludar_persona("Sofía")
saludar_persona("Mateo")


# ---------------------------------------------------------
# 2. VARIOS PARÁMETROS (Separados por coma)
# ---------------------------------------------------------
# OJO con el orden: el primer dato va al primer parámetro, el segundo al segundo.

def calcular_precio_final(precio, descuento):
    total = precio - descuento
    print("Precio original: $", precio)
    print("Precio con descuento: $", total)
    print("-" * 30)

calcular_precio_final(5000, 1000)
calcular_precio_final(12000, 2500)


# ---------------------------------------------------------
# 3. PARÁMETROS CON VALOR POR DEFECTO (Opcional)
# ---------------------------------------------------------
# Si le ponés un '=' en la definición, ese dato pasa a ser opcional.
# Si no te lo pasan al llamar la función, usa el valor por defecto.

def bienvenida(usuario, rol="Invitado"):
    print("Usuario:", usuario, "| Rol:", rol)

bienvenida("Camila", "Administradora")   # Usa el rol que le pasamos
bienvenida("Juan")                       # Como no pasamos rol, usa "Invitado"
