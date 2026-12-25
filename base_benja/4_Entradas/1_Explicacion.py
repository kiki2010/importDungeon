"""
INTRODUCCIÓN AL INPUT (Interacción con el usuario)

Hasta ahora veníamos escribiendo los valores directamente en el código
(por ejemplo: edad = 20). Pero en un programa real, los datos los escribe
la persona que usa el programa.

Para eso existe input(): frena el programa, muestra un mensaje en pantalla
y espera a que el usuario escriba algo y apriete ENTER.
"""

# ---------------------------------------------------------
# 1. CÓMO SE USA (Sintaxis básica)
# ---------------------------------------------------------
# Siempre conviene guardar lo que responde el usuario adentro de una variable,
# porque si no, el dato se pierde.

nombre = input("¿Cómo te llamás? ")
print("Hola,", nombre)


# ---------------------------------------------------------
# 2. REGLA DE ORO: TODO ENTRA COMO TEXTO (str)
# ---------------------------------------------------------
# Sin importar si el usuario escribe letras o números, Python siempre
# guarda el resultado de un input() como texto (string).

numero = input("Escribí un número: ")
# Si acá intentaras hacer: numero + 5 -> Daría ERROR (no se puede sumar texto + número).


# ---------------------------------------------------------
# 3. LO QUE VAMOS A VER MÁS ADELANTE SOBRE INPUT
# ---------------------------------------------------------
# En los próximos archivos vamos a profundizar en:
# - Cómo convertir ese texto a número (int y float) para hacer cuentas y comparaciones.
# - Cómo combinar input() con condicionales (if / elif / else).
# - Cómo limpiar y validar lo que escribe el usuario (espacios, mayúsculas, etc.).