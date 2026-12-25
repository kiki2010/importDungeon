"""
SOLUCIONES DE REFERENCIA - DESAFÍOS PROGRESIVOS (Para el profe)
"""

# ==============================================================================
# SOLUCIÓN ACTIVIDAD 1
# ==============================================================================
nombre_cliente = "  juan perez  ".strip().title()
edad = 24
total_compra = 28000.0
es_cliente_vip = False
tiene_deuda = False
codigo_descuento = "PROMO2026"

puede_comprar = (edad >= 18) and (not tiene_deuda)
envio_gratis = (total_compra > 25000) or es_cliente_vip
aplica_cupon = (codigo_descuento == "PROMO2026") and (total_compra >= 10000)
ahorro_estimado = total_compra * 0.10

print("Cliente:", nombre_cliente)
print("Puede comprar:", puede_comprar)
print("Envío gratis:", envio_gratis)
print("Aplica cupón:", aplica_cupon)
print("Ahorro estimado: $", ahorro_estimado)


# ==============================================================================
# SOLUCIÓN ACTIVIDAD 2
# ==============================================================================
edad = 26
ingresos_mensuales = 850000
antiguedad_laboral = 2
tiene_garante = False
monto_solicitado = 1500000

if edad >= 21 and edad <= 65:
    if ingresos_mensuales >= 600000 and antiguedad_laboral >= 1:
        tope = ingresos_mensuales * 3
        if monto_solicitado <= tope:
            print("Préstamo APROBADO de forma directa.")
        else:
            print(f"Préstamo aprobado PARCIALMENTE (monto máximo permitido: ${tope}).")
    else:
        if tiene_garante:
            print("Préstamo APROBADO con respaldo de garante.")
        else:
            print("Solicitud rechazada: ingresos insuficientes y sin garante.")
else:
    print("Solicitud rechazada: fuera de rango etario.")


# ==============================================================================
# SOLUCIÓN ACTIVIDAD 3
# ==============================================================================
cliente = input("Nombre completo: ").strip().title()
edad = int(input("Edad: "))
pelicula = input("Película (1: Comedia ATP | 2: Acción +13 | 3: Terror +18): ").strip()
cantidad = int(input("Cantidad de entradas: "))
tarjeta = input("¿Tenés tarjeta de descuento? (si/no): ").strip().lower()

precio_unitario = 5000

if pelicula not in ["1", "2", "3"]:
    print("Opción de película inválida.")
elif (pelicula == "2" and edad < 13) or (pelicula == "3" and edad < 18):
    print("No tenés la edad permitida para ver esta película.")
else:
    subtotal = cantidad * precio_unitario
    if tarjeta == "si":
        total = subtotal * 0.80
    else:
        total = subtotal

    print(f"
--- TICKET DE {cliente.upper()} ---")
    print(f"Opción elegida: {pelicula} | Entradas: {cantidad}")
    print(f"Total a pagar: ${total}")
    if cantidad >= 4:
        print("¡Ganaste un combo de pochoclos gratis!")


# ==============================================================================
# SOLUCIÓN ACTIVIDAD 4
# ==============================================================================
vidas = 3
puntaje = 0

for i in range(1, 6):
    if vidas == 0:
        break

    num1 = i * 4
    num2 = i + 7
    correcta = num1 + num2
    print(f"
Desafío {i}/5:")

    while vidas > 0:
        respuesta = int(input(f"¿Cuánto es {num1} + {num2}? "))
        if respuesta == correcta:
            print("¡Correcto! +10 puntos.")
            puntaje += 10
            break
        else:
            vidas -= 1
            if vidas > 0:
                print(f"Incorrecto. Te quedan {vidas} vidas.")
            else:
                print("¡Sin vidas! Juego terminado.")

print(f"
Resumen final -> Puntaje: {puntaje} | Vidas restantes: {vidas}")


# ==============================================================================
# SOLUCIÓN ACTIVIDAD 5
# ==============================================================================
playlist = ["Bohemian Rhapsody", "Persiana Americana", "Blinding Lights"]

while True:
    print("
--- MI PLAYLIST ---")
    print("1. Ver playlist")
    print("2. Agregar canción al final")
    print("3. Insertar canción como 'Siguiente'")
    print("4. Eliminar canción")
    print("5. Ordenar alfabéticamente")
    print("6. Salir")

    opcion = input("Elegí una opción: ").strip()

    if opcion == "1":
        for idx, cancion in enumerate(playlist):
            print(f"{idx + 1}. {cancion}")
    elif opcion == "2":
        nueva = input("Nombre de la canción: ").strip().title()
        playlist.append(nueva)
        print("Canción agregada al final.")
    elif opcion == "3":
        siguiente = input("Canción a poner siguiente: ").strip().title()
        playlist.insert(1, siguiente)
        print("Agregada como siguiente.")
    elif opcion == "4":
        borrar = input("Canción a eliminar: ").strip().title()
        if borrar in playlist:
            playlist.remove(borrar)
            print("Canción eliminada.")
        else:
            print("Esa canción no está en la playlist.")
    elif opcion == "5":
        playlist.sort()
        print("Playlist ordenada.")
    elif opcion == "6":
        print(f"Saliendo... Quedaron {len(playlist)} canciones en tu lista.")
        break
    else:
        print("Opción inválida.")


# ==============================================================================
# SOLUCIÓN ACTIVIDAD 6
# ==============================================================================
def cargar_notas():
    notas = []
    cant = int(input("¿Cuántas notas vas a cargar? "))
    for i in range(cant):
        nota = float(input(f"Nota {i + 1} (1 a 10): "))
        while nota < 1 or nota > 10:
            nota = float(input("Error. Ingresá una nota válida (1 a 10): "))
        notas.append(nota)
    return notas

def calcular_promedio(lista_notas):
    suma = 0
    for n in lista_notas:
        suma += n
    return round(suma / len(lista_notas), 2)

def obtener_extremos(lista_notas):
    mayor = lista_notas[0]
    menor = lista_notas[0]
    for n in lista_notas:
        if n > mayor:
            mayor = n
        if n < menor:
            menor = n
    return mayor, menor

def evaluar_estado(promedio):
    if promedio >= 7:
        return "Promocionado"
    elif promedio >= 4:
        return "Aprobado a final"
    else:
        return "Recursa"

mis_notas = cargar_notas()
prom = calcular_promedio(mis_notas)
alta, baja = obtener_extremos(mis_notas)
estado = evaluar_estado(prom)

print("
--- BOLETÍN FINAL ---")
print("Notas cargadas:", mis_notas)
print("Promedio:", prom)
print(f"Nota más alta: {alta} | Nota más baja: {baja}")
print("Condición:", estado)


# ==============================================================================
# SOLUCIÓN ACTIVIDAD 7
# ==============================================================================
inventario = [
    {"nombre": "Alfajor", "precio": 1200, "stock": 10},
    {"nombre": "Gaseosa", "precio": 2500, "stock": 5},
    {"nombre": "Papas Fritas", "precio": 1800, "stock": 0},
    {"nombre": "Chocolate", "precio": 2200, "stock": 8}
]

def mostrar_inventario(lista_prod):
    print("
--- INVENTARIO ---")
    for prod in lista_prod:
        estado = f"Stock: {prod['stock']}" if prod["stock"] > 0 else "[SIN STOCK]"
        print(f"- {prod['nombre']} | ${prod['precio']} | {estado}")

def buscar_producto(lista_prod, nombre_buscado):
    for prod in lista_prod:
        if prod["nombre"].lower() == nombre_buscado.lower():
            return prod
    return None

def registrar_venta(lista_prod):
    nombre = input("Producto a vender: ").strip()
    prod = buscar_producto(lista_prod, nombre)
    if prod is None:
        print("Producto no encontrado.")
        return 0
    cantidad = int(input("Cantidad a vender: "))
    if cantidad <= 0 or cantidad > prod["stock"]:
        print("Stock insuficiente o cantidad inválida.")
        return 0
    prod["stock"] -= cantidad
    total = prod["precio"] * cantidad
    print(f"Venta realizada. Total: ${total}")
    return total

def reponer_stock(lista_prod):
    nombre = input("Producto a reponer/agregar: ").strip().title()
    prod = buscar_producto(lista_prod, nombre)
    if prod is not None:
        cant = int(input("Unidades a sumar al stock: "))
        prod["stock"] += cant
        print("Stock actualizado.")
    else:
        precio = float(input("Producto nuevo. Ingresá su precio: $"))
        stock = int(input("Ingresá su stock inicial: "))
        lista_prod.append({"nombre": nombre, "precio": precio, "stock": stock})
        print("Producto agregado al inventario.")

caja_total = 0

while True:
    print("
=== SISTEMA DE TIENDA ===")
    print("1. Ver inventario")
    print("2. Realizar venta")
    print("3. Reponer stock / Agregar producto")
    print("4. Ver recaudación y salir")

    op = input("Elegí una opción: ").strip()

    if op == "1":
        mostrar_inventario(inventario)
    elif op == "2":
        caja_total += registrar_venta(inventario)
    elif op == "3":
        reponer_stock(inventario)
    elif op == "4":
        print(f"Caja final del día: ${caja_total}. ¡Hasta mañana!")
        break
    else:
        print("Opción inválida.")
