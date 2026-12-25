"""
INTRODUCCIÓN A LOS DICCIONARIOS (Guardar datos con etiqueta y valor)

En una lista, para buscar un dato necesitás saber su posición (índice 0, 1, 2...).
Si tenés ["Lucas", 25, "Córdoba"], tenés que acordarte de memoria qué significa cada posición.

Un DICCIONARIO soluciona eso: en vez de usar números de posición, guarda
los datos en parejas de CLAVE : VALOR (como una ficha personal o un diccionario real,
donde buscás una palabra y te da su significado).
"""

# ---------------------------------------------------------
# 1. CÓMO SE CREA UN DICCIONARIO
# ---------------------------------------------------------
# Se escriben entre llaves { } y cada dato tiene el formato: "clave": valor

persona = {
    "nombre": "Lucas",
    "edad": 25,
    "ciudad": "Córdoba",
    "es_estudiante": True
}

diccionario_vacio = {}   # También podés arrancarlo vacío e ir llenándolo

print(persona)


# ---------------------------------------------------------
# 2. CARACTERÍSTICAS CLAVE DE LOS DICCIONARIOS
# ---------------------------------------------------------
# - Se accede por su CLAVE (etiqueta), no por número de posición.
# - Las claves NO se pueden repetir (si repetís una, se pisa la anterior).
# - Son MODIFICABLES: podés agregar, cambiar o borrar claves cuando quieras.
# - Los valores pueden ser cualquier cosa: texto, números, listas, ¡hasta otro diccionario!


# ---------------------------------------------------------
# 3. LO QUE VAMOS A VER EN LOS PRÓXIMOS ARCHIVOS
# ---------------------------------------------------------
# 1. Cómo leer, agregar, modificar y borrar datos adentro de un diccionario.
# 2. Métodos útiles (.keys(), .values(), .items(), .get()) y recorrido con 'for'.
# 3. Listas de diccionarios (cómo se guardan bases de datos reales).
# 4. Ejercicios dinámicos + soluciones de referencia.
