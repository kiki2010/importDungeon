"""
LEER, AGREGAR, MODIFICAR Y BORRAR DATOS EN UN DICCIONARIO

En lugar de usar corchetes con números como lista[0], acá usamos
corchetes con el nombre de la clave: diccionario["clave"]
"""

auto = {
    "marca": "Toyota",
    "modelo": "Corolla",
    "anio": 2020,
    "color": "Blanco"
}


# ---------------------------------------------------------
# 1. LEER UN DATO POR SU CLAVE
# ---------------------------------------------------------

print("Marca:", auto["marca"])
print("Año:", auto["anio"])

# Forma segura con .get("clave"):
# Si ponés auto["precio"] y no existe, Python tira error y frena el programa.
# Con .get("precio"), si no existe devuelve None (o un mensaje que elijas) sin romperse.
print("Precio:", auto.get("precio", "No informado"))


# ---------------------------------------------------------
# 2. MODIFICAR UN DATO EXISTENTE
# ---------------------------------------------------------
# Si la clave YA existe, asignarle un valor nuevo la actualiza.

auto["color"] = "Negro"
print("Color actualizado:", auto["color"])


# ---------------------------------------------------------
# 3. AGREGAR UNA CLAVE NUEVA
# ---------------------------------------------------------
# Si la clave NO existía, Python la crea automáticamente al final.

auto["kilometros"] = 45000
print("Auto con dato nuevo:", auto)


# ---------------------------------------------------------
# 4. BORRAR UNA CLAVE
# ---------------------------------------------------------

del auto["anio"]           # Borra la clave 'anio' y su valor
# También podés usar: auto.pop("modelo")

print("Diccionario final:", auto)
