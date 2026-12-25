"""
DESAFÍOS PROGRESIVOS (Para hacer a medida que avanzás en el curso)

¿Cómo funciona este archivo?
Tal como dice la carpeta 0_Leer, cada actividad está pensada para que la resuelvas
apenas termines la carpeta correspondiente. Cada desafío integra TODO lo que
aprendiste en las carpetas anteriores y va subiendo de nivel y extensión (entre 20 y 60 líneas).

Orden recomendado:
- Actividad 1 -> Al terminar Carpeta 2 (Operadores)
- Actividad 2 -> Al terminar Carpeta 3 (Condicionales)
- Actividad 3 -> Al terminar Carpeta 4 (Entradas / input)
- Actividad 4 -> Al terminar Carpeta 5 (Bucles while y for)
- Actividad 5 -> Al terminar Carpeta 6 (Listas)
- Actividad 6 -> Al terminar Carpeta 7 (Funciones)
- Actividad 7 -> Al terminar Carpeta 8 (Diccionarios) - ¡Proyecto Final!

Tip: Comentá con # los bloques de las actividades que ya resolviste para probar cada una limpia.
Obligatorio: no se podra acceder al archivo de soluciones hasta haber completado todos los ejercicios,
             si accedes a las soluciones se perdera el progreso de aprendizaje y no habra un ezfuerzo real

"""

# ==============================================================================
# ACTIVIDAD 1 (Al terminar Carpeta 2: Variables + Operadores)
# Tema: Validador lógico de perfil y envío gratis (~20-25 líneas)
# ==============================================================================
"""
Consigna:
Imaginá el sistema interno de una tienda online que evalúa si un cliente
accede a beneficios sin usar todavía 'if' (solo variables, operadores matemáticos,
comparativos y lógicos: and, or, not).

1. Creá estas variables con datos inventados por vos:
   - nombre_cliente (str, ej: "  juan perez  ")
   - edad (int)
   - total_compra (float)
   - es_cliente_vip (bool)
   - tiene_deuda (bool)
   - codigo_descuento (str, ej: "PROMO2026")
2. Limpiá el nombre del cliente usando métodos de string (.strip().title()) y guardalo.
3. Creá variables booleanas evaluando las siguientes reglas con operadores:
   - 'puede_comprar': tiene que ser mayor o igual a 18 años Y NO tener deuda.
   - 'envio_gratis': el total de compra supera los $25.000 O es cliente VIP.
   - 'aplica_cupon': el código es exactamente igual a "PROMO2026" Y el total es al menos $10.000.
   - 'descuento_calculado': si aplica cupón vale 2000, pero como todavía no usamos 'if',
     calculá: total_compra * 0.10 (un 10% estimado) y guardalo en 'ahorro_estimado'.
4. Imprimí un resumen prolijo mostrando el nombre limpio, el ahorro estimado y
   el resultado True/False de cada condición.
"""

# Escribí tu código de la Actividad 1 acá abajo:




# ==============================================================================
# ACTIVIDAD 2 (Al terminar Carpeta 3: Condicionales + Operadores)
# Tema: Evaluador de crédito bancario (~25-35 líneas)
# ==============================================================================
"""
Consigna:
Vas a programar el motor de decisión de un banco que evalúa si le otorga un
préstamo a una persona (usando variables fijas arriba y condicionales anidados).

1. Definí las siguientes variables de prueba (después cambialas para probar otros caminos):
   - edad = 26
   - ingresos_mensuales = 850000
   - antiguedad_laboral = 2   # en años
   - tiene_garante = False
   - monto_solicitado = 1500000
2. Programá la evaluación con estas reglas:
   - Primero verificá si 'edad' está entre 21 y 65 años inclusive:
     * Si NO cumple la edad, imprimí: "Solicitud rechazada: fuera de rango etario."
     * Si SÍ cumple la edad, entrá a evaluar sus ingresos:
       - Si 'ingresos_mensuales' >= 600000 Y 'antiguedad_laboral' >= 1:
         -> Si 'monto_solicitado' <= ingresos_mensuales * 3:
            Imprimí: "Préstamo APROBADO de forma directa."
         -> Sino:
            Imprimí: "Préstamo aprobado PARCIALMENTE (monto máximo permitido: $[ingresos * 3])."
       - Sino (si no llega con ingresos o antigüedad):
         -> Si 'tiene_garante' == True:
            Imprimí: "Préstamo APROBADO con respaldo de garante."
         -> Sino:
            Imprimí: "Solicitud rechazada: ingresos insuficientes y sin garante."
"""

# Escribí tu código de la Actividad 2 acá abajo:




# ==============================================================================
# ACTIVIDAD 3 (Al terminar Carpeta 4: Entradas / input + Condicionales)
# Tema: Terminal de compra de entradas de cine (~30-40 líneas)
# ==============================================================================
"""
Consigna:
Creá un sistema interactivo por consola para vender entradas de cine.

1. Pedile al usuario:
   - Su nombre completo (limpialo con .strip().title()).
   - Su edad (convertila a int).
   - Qué película quiere ver: "1" (Comedia - ATP), "2" (Acción - +13) o "3" (Terror - +18).
   - Cantidad de entradas (int).
   - Si tiene tarjeta de descuento ("si" / "no" -> limpialo con .strip().lower()).
2. Validaciones y cálculos:
   - El precio base por entrada es $5000.
   - Si elige la opción "2" y tiene menos de 13 años, O elige la "3" y tiene menos de 18:
     Imprimí un mensaje avisando que no tiene la edad permitida para esa película.
   - Si tiene edad permitida (o eligió la opción "1"):
     * Calculá el subtotal (cantidad * 5000).
     * Si respondió que tiene tarjeta ("si"), aplicá un 20% de descuento.
     * Si compra 4 entradas o más, sumá un mensaje: "¡Ganaste un combo de pochoclos gratis!".
     * Imprimí el ticket final con el nombre del cliente, película elegida,
       cantidad de entradas y total a pagar.
   - Si ingresó una opción de película distinta de "1", "2" o "3", avisá "Opción inválida".
"""

# Escribí tu código de la Actividad 3 acá abajo:




# ==============================================================================
# ACTIVIDAD 4 (Al terminar Carpeta 5: Bucles while y for)
# Tema: Simulador de entrenamiento / Juego de reflejos matemáticos (~35-45 líneas)
# ==============================================================================
"""
Consigna:
Vas a crear un juego por consola donde el jugador tiene 3 vidas para superar
una ronda de 5 desafíos matemáticos.

1. Inicializá:
   - vidas = 3
   - puntaje = 0
2. Usá un bucle 'for' de 5 vueltas (del 1 al 5) para generar 5 preguntas:
   - En cada vuelta, calculá dos números distintos usando la variable del bucle
     (por ejemplo: num1 = i * 4 y num2 = i + 7) para que cada pregunta cambie sola.
   - Calculá cuál es la respuesta correcta (num1 + num2).
3. Adentro del 'for', usá un bucle 'while' para pedirle al usuario el resultado
   de "num1 + num2 = " mientras le queden vidas:
   - Si acierta:
     * Sumá 10 puntos al puntaje.
     * Imprimí "¡Correcto!" y usá 'break' para pasar a la siguiente pregunta del 'for'.
   - Si se equivoca:
     * Restá 1 vida.
     * Si todavía tiene vidas > 0, avisale cuántas le quedan para que reintente la misma pregunta.
     * Si vidas == 0, imprimí "¡Sin vidas! Juego terminado." y cortá el bucle.
4. Si al terminar una vuelta 'vidas == 0', frená también el bucle 'for' principal.
5. Al final de todo, mostrale su puntaje final y cuántas vidas le sobraron.
"""

# Escribí tu código de la Actividad 4 acá abajo:




# ==============================================================================
# ACTIVIDAD 5 (Al terminar Carpeta 6: Listas)
# Tema: Gestor interactivo de lista de reproducción (Playlist) (~40-50 líneas)
# ==============================================================================
"""
Consigna:
Creá un programa con menú interactivo para administrar una playlist de música.

1. Arrancá con una lista con 3 canciones iniciales a tu elección (ej: ["Canción A", "Canción B", "Canción C"]).
2. Usá un bucle 'while True' que muestre este menú en cada vuelta:
   1. Ver playlist completa (numerada del 1 en adelante usando un 'for')
   2. Agregar una canción al final
   3. Insertar una canción como "Siguiente" (en la posición 1 de la lista)
   4. Eliminar una canción por su nombre (verificando primero con 'in' si existe)
   5. Ordenar playlist alfabéticamente
   6. Salir
3. Programá cada opción:
   - Limpiá los nombres de canciones ingresados con .strip().title().
   - Si elige eliminar una canción que NO está en la lista, avisale sin que el programa tire error.
   - Al elegir "6", mostrale cuántas canciones quedaron en total (len) y cerrá el programa con 'break'.
"""

# Escribí tu código de la Actividad 5 acá abajo:




# ==============================================================================
# ACTIVIDAD 6 (Al terminar Carpeta 7: Funciones)
# Tema: Sistema modular de calificaciones de un curso (~45-55 líneas)
# ==============================================================================
"""
Consigna:
Dividí un programa de análisis de notas en funciones independientes y reutilizables.

1. Creá estas 4 funciones (cada una debe usar 'return', no solo 'print'):
   - 'cargar_notas()': pide al usuario cuántas notas va a cargar, las pide una por una
     en un bucle 'for' (validando con 'while' que cada nota esté entre 1 y 10)
     y devuelve la lista completa de notas.
   - 'calcular_promedio(lista_notas)': recibe la lista y devuelve el promedio redondeado
     (podés usar round(promedio, 2)).
   - 'obtener_extremos(lista_notas)': recibe la lista, busca la nota más alta y la más baja
     y devuelve ambas (ej: return nota_max, nota_min).
   - 'evaluar_estado(promedio)': recibe el promedio y devuelve:
     "Promocionado" (si >= 7), "Aprobado a final" (si >= 4) o "Recursa" (si < 4).
2. En el programa principal (fuera de las funciones):
   - Llamá a 'cargar_notas()' y guardá la lista.
   - Pasale esa lista a las otras funciones para obtener el promedio, los extremos y el estado.
   - Imprimí un boletín final completo con todos esos resultados.
"""

# Escribí tu código de la Actividad 6 acá abajo:




# ==============================================================================
# ACTIVIDAD 7 (Al terminar Carpeta 8: Diccionarios) - ¡PROYECTO FINAL INTEGRADOR!
# Tema: Sistema de Gestión de Inventario y Ventas de un Kiosco/Tienda (~50-60 líneas)
# ==============================================================================
"""
Consigna:
Este desafío reúne TODO el curso: variables, operadores, condicionales, input,
bucles while/for, listas, funciones y diccionarios.

1. Creá una lista de diccionarios llamada 'inventario' con al menos 4 productos iniciales.
   Cada producto debe tener las claves: "nombre", "precio" y "stock".
   Ejemplo: {"nombre": "Alfajor", "precio": 1200, "stock": 10}
2. Creá funciones para manejar el sistema:
   - 'mostrar_inventario(lista_prod)': recorre los diccionarios e imprime nombre, precio y stock
     (si el stock es 0, mostrar "[SIN STOCK]").
   - 'buscar_producto(lista_prod, nombre_buscado)': busca el producto en la lista (sin importar
     mayúsculas/minúsculas). Si lo encuentra, devuelve el diccionario de ese producto;
     si no existe, devuelve None.
   - 'registrar_venta(lista_prod)': pide el nombre del producto y la cantidad a vender.
     Usa 'buscar_producto()'. Si existe y alcanza el stock, descuenta la cantidad del stock,
     calcula el total cobrado y lo devuelve (return). Si no existe o no alcanza el stock,
     avisa por pantalla y devuelve 0.
   - 'reponer_stock(lista_prod)': pide el nombre del producto y cuántas unidades llegaron,
     y se las suma al stock actual (o permite crear un producto nuevo si no existía).
3. Creá el menú principal con 'while True' llevando una variable 'caja_total = 0':
   1. Ver inventario
   2. Realizar venta (suma lo devuelto por 'registrar_venta' a 'caja_total')
   3. Reponer stock / Agregar producto
   4. Ver recaudación del día (caja_total) y salir
"""

# Escribí tu código de la Actividad 7 acá abajo:
