LECCION = {
 titulo: {"es": "Desafíos", "en": "Challenges"},
 secciones: [
  { titulo: {"es": "La mazmorra final", "en": "The final dungeon"},
    texto: {"es": "Siete actividades que suben de nivel e integran todo lo del curso.", "en": "Seven activities of rising difficulty that bring the whole course together."},
    codigo: `# Consejo: resolvelas en orden` }
 ],
 ejemplo: `print("Bienvenido a la mazmorra final")
for nivel in range(1, 8):
    print("Nivel", nivel, "te espera")`,
 desafios: [
  { titulo: {"es": "Actividad 1: Tienda online", "en": "Activity 1: Online store"}, tipo: "codigo", consigna: {"es": "Resolvé y ejecutá para comprobar. Podés comentar con # lo que ya hiciste.", "en": "Solve and run to check (instructions are in Spanish). Comment out with # what you've finished."},
    codigo: `# Sin usar 'if'. Creá nombre_cliente, edad, total_compra, es_cliente_vip,
# tiene_deuda y codigo_descuento. Limpiá el nombre con .strip().title().
# puede_comprar: 18 años o más y sin deuda.
# envio_gratis: total mayor a 25000 o cliente VIP.
# aplica_cupon: código "PROMO2026" y total de al menos 10000.
# ahorro_estimado: total_compra * 0.10
# Imprimí un resumen con todo.
` },
  { titulo: {"es": "Actividad 2: Crédito bancario", "en": "Activity 2: Bank loan"}, tipo: "codigo", consigna: {"es": "Resolvé y ejecutá para comprobar. Podés comentar con # lo que ya hiciste.", "en": "Solve and run to check (instructions are in Spanish). Comment out with # what you've finished."},
    codigo: `# edad = 26, ingresos_mensuales = 850000, antiguedad_laboral = 2,
# tiene_garante = False, monto_solicitado = 1500000
# Edad fuera de 21 a 65: "Solicitud rechazada: fuera de rango etario."
# Ingresos >= 600000 y antigüedad >= 1:
#   monto <= ingresos * 3: "Préstamo APROBADO de forma directa."
#   sino: "Préstamo aprobado PARCIALMENTE (monto máximo permitido: $...)."
# Si no llega: con garante "Préstamo APROBADO con respaldo de garante."
#   sino: "Solicitud rechazada: ingresos insuficientes y sin garante."
` },
  { titulo: {"es": "Actividad 3: Entradas de cine", "en": "Activity 3: Cinema tickets"}, tipo: "codigo", consigna: {"es": "Resolvé y ejecutá para comprobar. Podés comentar con # lo que ya hiciste.", "en": "Solve and run to check (instructions are in Spanish). Comment out with # what you've finished."},
    codigo: `# Pedí nombre (.strip().title()), edad, película, cantidad y tarjeta (si/no).
# "1" Comedia ATP, "2" Acción +13, "3" Terror +18. Otra: "Opción inválida".
# Si no tiene la edad, avisá. Si la tiene: $5000 por entrada,
# 20% de descuento con tarjeta y, con 4 o más, combo de pochoclos gratis.
# Imprimí el ticket: nombre, película, cantidad y total.
` },
  { titulo: {"es": "Actividad 4: Reflejos matemáticos", "en": "Activity 4: Math reflexes"}, tipo: "codigo", consigna: {"es": "Resolvé y ejecutá para comprobar. Podés comentar con # lo que ya hiciste.", "en": "Solve and run to check (instructions are in Spanish). Comment out with # what you've finished."},
    codigo: `# vidas = 3, puntaje = 0. Con un for, hacé 5 preguntas de suma
# (por ejemplo num1 = i * 4 y num2 = i + 7).
# Con while, pedí la respuesta mientras queden vidas.
# Acierto: +10 puntos y break. Error: -1 vida y avisá cuántas quedan.
# Sin vidas: "¡Sin vidas! Juego terminado." y cortá los dos bucles.
# Al final mostrá puntaje y vidas.
` },
  { titulo: {"es": "Actividad 5: Playlist", "en": "Activity 5: Playlist"}, tipo: "codigo", consigna: {"es": "Resolvé y ejecutá para comprobar. Podés comentar con # lo que ya hiciste.", "en": "Solve and run to check (instructions are in Spanish). Comment out with # what you've finished."},
    codigo: `# Lista con 3 canciones y menú con while True:
# 1 Ver numerada  2 Agregar al final  3 Insertar como siguiente (posición 1)
# 4 Eliminar (verificá con in)  5 Ordenar  6 Salir (mostrá cuántas quedaron)
# Limpiá los nombres con .strip().title()
` },
  { titulo: {"es": "Actividad 6: Calificaciones", "en": "Activity 6: Grades"}, tipo: "codigo", consigna: {"es": "Resolvé y ejecutá para comprobar. Podés comentar con # lo que ya hiciste.", "en": "Solve and run to check (instructions are in Spanish). Comment out with # what you've finished."},
    codigo: `# Funciones con return:
# cargar_notas(): pide cuántas y cada una (validá entre 1 y 10 con while)
# calcular_promedio(lista_notas): redondeado con round(x, 2)
# obtener_extremos(lista_notas): devuelve la más alta y la más baja
# evaluar_estado(promedio): "Promocionado" (>= 7),
#   "Aprobado a final" (>= 4) o "Recursa"
# Imprimí el boletín final.
` },
  { titulo: {"es": "Actividad 7: Proyecto final: kiosco", "en": "Activity 7: Final project: shop"}, tipo: "codigo", consigna: {"es": "Resolvé y ejecutá para comprobar. Podés comentar con # lo que ya hiciste.", "en": "Solve and run to check (instructions are in Spanish). Comment out with # what you've finished."},
    codigo: `# 'inventario': lista con 4 productos o más ("nombre", "precio", "stock").
# mostrar_inventario(lista_prod): si stock es 0, "[SIN STOCK]"
# buscar_producto(lista_prod, nombre): sin importar mayúsculas; o None
# registrar_venta(lista_prod): si hay stock, lo descuenta y devuelve el total;
#   sino avisa y devuelve 0
# reponer_stock(lista_prod): suma unidades o crea el producto
# Menú while True con caja_total = 0:
# 1 Ver  2 Vender  3 Reponer  4 Ver recaudación y salir
` }
 ]
};