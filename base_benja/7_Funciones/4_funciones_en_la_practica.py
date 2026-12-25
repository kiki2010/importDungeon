"""
FUNCIONES COMBINADAS CON LISTAS, BUCLES E INPUT

Acá es donde todo lo que aprendiste hasta ahora se junta:
podés armar un programa dividido en funciones chicas y claras,
en lugar de tener un archivo gigante y desordenado.
"""

# ---------------------------------------------------------
# 1. FUNCIÓN QUE PROCESA UNA LISTA
# ---------------------------------------------------------

def calcular_promedio(lista_notas):
    suma = 0
    for nota in lista_notas:
        suma += nota
    
    promedio = suma / len(lista_notas)
    return promedio

notas_alumno = [8, 9, 7, 10]
mi_promedio = calcular_promedio(notas_alumno)
print("El promedio del alumno es:", mi_promedio)


# ---------------------------------------------------------
# 2. FUNCIÓN QUE FILTRA DATOS
# ---------------------------------------------------------

def obtener_pares(numeros):
    solo_pares = []
    for n in numeros:
        if n % 2 == 0:
            solo_pares.append(n)
    return solo_pares

mezcla = [1, 4, 7, 10, 13, 16, 20]
pares_encontrados = obtener_pares(mezcla)
print("Números pares:", pares_encontrados)


# ---------------------------------------------------------
# 3. MINI PROGRAMA MODULAR (Usando varias funciones juntas)
# ---------------------------------------------------------

def calcular_iva(precio):
    return precio * 1.21

def mostrar_ticket(producto, precio_base):
    final = calcular_iva(precio_base)   # Una función puede llamar a otra
    print(f"Producto: {producto} | Sin IVA: ${precio_base} | Con IVA: ${final}")

nombre_prod = input("Ingresá el nombre del producto: ").strip().title()
valor_prod = float(input("Ingresá el precio sin IVA: $"))

mostrar_ticket(nombre_prod, valor_prod)
