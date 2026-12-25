"""
FUNCIONES Y MÉTODOS ÚTILES PARA USAR CON INPUT

Cuando una persona escribe por teclado, puede dejar espacios de más
o mezclar mayúsculas y minúsculas. Python tiene herramientas de texto
(métodos de strings) para limpiar y validar lo que ingresó.

En estas funciones, se pueden utilizar las anteriormente mencionadas
en los strings como .lower() o .count().
"""

# ---------------------------------------------------------
# 1. .strip() -> Borra espacios sobrantes al principio y al final
# ---------------------------------------------------------
# Evita errores si el usuario escribe "   hola   " con espacios sin querer.

usuario = input("Creá tu nombre de usuario: ").strip()
print("Usuario guardado: '" + usuario + "'")


# ---------------------------------------------------------
# 2. .lower() y .upper() -> Pasar todo a minúscula o MAYÚSCULA
# ---------------------------------------------------------
# Clave para comparar respuestas sin importar cómo escribió el usuario
# (ej: "Si", "SI", "si", "sI").

respuesta = input("¿Querés continuar? (si/no): ").strip().lower()

if respuesta == "si":
    print("Continuando con el programa...")
else:
    print("Programa finalizado.")


# ---------------------------------------------------------
# 3. .capitalize() y .title() -> Dar formato prolijo a nombres
# ---------------------------------------------------------
# .capitalize() -> primera letra en mayúscula ("juan perez" -> "Juan perez")
# .title()      -> primera letra de CADA palabra en mayúscula ("juan perez" -> "Juan Perez")

nombre_completo = input("Ingresá tu nombre y apellido: ").strip().title()
print("Bienvenido,", nombre_completo)


# ---------------------------------------------------------
# 4. len() -> Contar cuántos caracteres escribió
# ---------------------------------------------------------
# Muy usado para validar contraseñas o códigos.

clave = input("Ingresá una contraseña (mínimo 6 caracteres): ")

if len(clave) >= 6:
    print("Contraseña válida.")
else:
    print("Error: la contraseña es muy corta, tiene solo", len(clave), "caracteres.")


# ---------------------------------------------------------
# 5. .isdigit() -> Verificar si lo que escribió son SOLO números
# ---------------------------------------------------------
# Sirve para evitar que el programa tire error si ponés int() y el usuario escribió letras.

dato = input("Ingresá tu código postal: ").strip()

if dato.isdigit():
    codigo = int(dato)
    print("Código postal registrado:", codigo)
else:
    print("Eso no es un número válido.")