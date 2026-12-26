LECCION = {
 titulo: {"es": "Funciones", "en": "Functions"},
 secciones: [
  { titulo: {"es": "Tus propias herramientas", "en": "Your own tools"},
    texto: {"es": "Una función es como una receta: se define una vez con def y se llama las veces que quieras. Definirla no la ejecuta.", "en": "A function is like a recipe: define it once with def and call it as often as you like. Defining it doesn't run it."},
    codigo: `def saludar():
    print("¡Hola! Bienvenido.")

saludar()
saludar()`,
    dato: { titulo: {"es": "Dato curioso", "en": "Fun fact"}, texto: {"es": "Las funciones evitan repetir código: un error se arregla en un solo lugar.", "en": "Functions avoid repeated code: a bug is fixed in one place."} } },
  { titulo: {"es": "Parámetros", "en": "Parameters"},
    texto: {"es": "Son los datos que la función recibe. Importa el orden, y con = tienen un valor por defecto.", "en": "The data a function receives. Order matters, and = sets a default value."},
    codigo: `def bienvenida(usuario, rol="Invitado"):
    print(usuario, "|", rol)

bienvenida("Camila", "Admin")
bienvenida("Juan")` },
  { titulo: {"es": "return", "en": "return"},
    texto: {"es": "print() solo muestra; return entrega el resultado para guardarlo o usarlo, y termina la función.", "en": "print() only shows; return hands the result back so you can store or use it, and ends the function."},
    codigo: `def sumar(a, b):
    return a + b

total = sumar(10, 25)
print(total * 2)` },
  { titulo: {"es": "Variables locales", "en": "Local variables"},
    texto: {"es": "Lo que se crea dentro de una función no existe afuera.", "en": "Whatever is created inside a function doesn't exist outside."},
    codigo: `def prueba():
    secreto = "Hola"
    print(secreto)

prueba()
# print(secreto)  daría error` },
  { titulo: {"es": "Combinar todo", "en": "Putting it together"},
    texto: {"es": "Las funciones trabajan con listas y bucles, y pueden llamar a otras funciones.", "en": "Functions work with lists and loops, and can call other functions."},
    codigo: `def obtener_pares(numeros):
    pares = []
    for n in numeros:
        if n % 2 == 0:
            pares.append(n)
    return pares

print(obtener_pares([1, 4, 7, 10]))` }
 ],
 ejemplo: `def atacar(enemigo, fuerza=10):
    return "Atacaste al " + enemigo + " con fuerza " + str(fuerza)

print(atacar("dragón", 50))
print(atacar("slime"))`,
 desafios: [
  { titulo: {"es": "Desafío 1: definir y llamar", "en": "Challenge 1: define and call"}, tipo: "codigo", consigna: {"es": "Resolvé y ejecutá para comprobar. Podés comentar con # lo que ya hiciste.", "en": "Solve and run to check (instructions are in Spanish). Comment out with # what you've finished."},
    codigo: `# EJERCICIO 1: creá mostrar_reglas() con 3 reglas de un juego y llamala 2 veces.


# EJERCICIO 2: creá area_rectangulo(base, altura) que imprima
# "El área es: [resultado]". Probala con distintos valores.
` },
  { titulo: {"es": "Desafío 2: return", "en": "Challenge 2: return"}, tipo: "codigo", consigna: {"es": "Resolvé y ejecutá para comprobar. Podés comentar con # lo que ya hiciste.", "en": "Solve and run to check (instructions are in Spanish). Comment out with # what you've finished."},
    codigo: `# EJERCICIO 3: completá los ___
___ convertir_a_pesos(dolares, cotizacion):
    pesos = dolares * cotizacion
    ___ pesos

total_pesos = convertir_a_pesos(50, 1200)
print("Tenés $", total_pesos)

# EJERCICIO 4: estado_clima(temperatura) devuelve "Frío" (< 15),
# "Templado" (<= 25) o "Caluroso". Pedí la temperatura con input().


# EJERCICIO 5: buscar_mayor(lista_numeros) devuelve el más grande usando for.
# Probala con [14, 52, 8, 91, 33]


# EJERCICIO 6: cajero. depositar(saldo_actual, monto) devuelve el nuevo saldo.
# retirar(saldo_actual, monto) resta si alcanza; si no, "Saldo insuficiente"
# y devuelve el saldo igual. Probalas con saldo = 10000.
` }
 ]
};