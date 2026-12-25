"""
HERRAMIENTAS EXTRA DEL FOR: Tabla de multiplicar, break/continue y enumerate

Al igual que en el while, en el bucle 'for' también podés usar
'break' (para frenar antes) y 'continue' (para saltar una vuelta).
"""

# ---------------------------------------------------------
# 1. EJEMPLO CLÁSICO: Tabla de multiplicar dinámica
# ---------------------------------------------------------

tabla = int(input("¿Qué tabla de multiplicar querés ver? "))

for i in range(1, 11):
    resultado = tabla * i
    print(tabla, "x", i, "=", resultado)


# ---------------------------------------------------------
# 2. break y continue EN UN FOR
# ---------------------------------------------------------
# Ejemplo: buscar la primera letra 'x' en un texto y frenar apenas aparece.

texto = "programacion_extrema"

for letra in texto:
    if letra == "_":
        continue   # Saltea el guion bajo y sigue con la siguiente letra
        
    if letra == "x":
        print("¡Encontré la X! Freno la búsqueda.")
        break      # Corta el for, no revisa las letras que siguen
        
    print(letra)


# ---------------------------------------------------------
# 3. enumerate() -> Obtener posición y letra al mismo tiempo
# ---------------------------------------------------------
# Si recorrés una palabra y necesitás saber en qué posición está cada letra:

nombre = "ANA"

for posicion, letra in enumerate(nombre):
    print("Posición", posicion, "-> Letra:", letra)