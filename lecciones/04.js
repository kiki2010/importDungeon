LECCION = {
  titulo: { es: 'Entradas', en: 'Input' },
  secciones: [
    { titulo: { es: 'Hablar con el usuario', en: 'Talking to the user' },
      texto: { es: 'input() frena el programa, muestra un mensaje y espera a que la persona escriba y apriete Enter. Guardá la respuesta en una variable o se pierde.', en: "input() pauses the program, shows a message and waits for the person to type and press Enter. Store the answer in a variable or it's lost." },
      codigo: `nombre = input("¿Cómo te llamás? ")
print("Hola,", nombre)` },
    { titulo: { es: 'Regla de oro: todo entra como texto', en: 'Golden rule: everything arrives as text' },
      texto: { es: 'input() siempre devuelve un str. Para hacer cuentas o comparar, convertilo con int() (enteros) o float() (decimales).', en: 'input() always returns a str. To do maths or compare, convert it with int() (whole numbers) or float() (decimals).' },
      codigo: `edad = int(input("¿Cuántos años tenés? "))
precio = float(input("Precio: $"))
print("El año que viene:", edad + 1)
print("Con IVA: $", precio * 1.21)`,
      dato: { titulo: { es: 'Ojo', en: 'Watch out' }, texto: { es: 'Los decimales van con punto (3.5), no con coma.', en: 'Decimals use a point (3.5), not a comma.' } } },
    { titulo: { es: 'input con condicionales', en: 'input with conditionals' },
      texto: { es: 'Una vez convertido el dato, ya podés hacerle preguntas.', en: 'Once the value is converted, you can ask questions about it.' },
      codigo: `nota = float(input("Tu nota: "))

if nota >= 7:
    print("¡Promocionaste!")
elif nota >= 4:
    print("Aprobaste, vas a final.")
else:
    print("A seguir practicando.")` },
    { titulo: { es: 'Limpiar el texto', en: 'Cleaning up text' },
      texto: { es: '.strip() borra espacios de los costados. .lower() y .upper() cambian a minúsculas o mayúsculas. .capitalize() pone mayúscula a la primera letra y .title() a cada palabra.', en: '.strip() removes surrounding spaces. .lower() and .upper() change case. .capitalize() capitalizes the first letter and .title() every word.' },
      codigo: `respuesta = input("¿Continuar? (si/no): ").strip().lower()
nombre = input("Nombre y apellido: ").strip().title()
print(respuesta, "-", nombre)`,
      dato: { titulo: { es: 'Dato curioso', en: 'Fun fact' }, texto: { es: 'Para Python, "Si", "SI" y "si" son tres textos distintos.', en: 'To Python, "Yes", "YES" and "yes" are three different strings.' } } },
    { titulo: { es: 'Validar lo que escriben', en: 'Validating input' },
      texto: { es: 'len() cuenta caracteres e .isdigit() revisa que haya solo números, para que int() no tire error.', en: "len() counts characters and .isdigit() checks there are only digits, so int() won't fail." },
      codigo: `clave = input("Contraseña (mínimo 6): ")
if len(clave) < 6:
    print("Muy corta:", len(clave))

dato = input("Código postal: ").strip()
if dato.isdigit():
    print("Registrado:", int(dato))
else:
    print("Eso no es un número.")` }
  ],
  ejemplo: `nombre = input("¿Cómo te llamás, aventurero? ").strip().title()
monedas = int(input("¿Cuántas monedas tenés? "))

if monedas >= 10:
    print(nombre + ", podés comprar la llave.")
else:
    print(nombre + ", te faltan", 10 - monedas, "monedas.")`,
  desafio: {
    tipo: "codigo",
    consigna: { es: 'Resolvé los 6 ejercicios y ejecutalos para comprobar que hacen lo pedido. Respondé cada pregunta en la casilla bajo la terminal.', en: 'Solve the 6 exercises (instructions are in Spanish) and run them to check they work. Answer each question in the box under the terminal.' },
    codigo: `# Tip: comentá con # los ejercicios que ya hiciste para probar de a uno.

# EJERCICIO 1: pedí la ciudad favorita e imprimí
# "Me encantaría viajar a [ciudad]"


# EJERCICIO 2: este código da error. Corregilo.
numero = input("Ingresá un número: ")
resultado = numero + 10
print("El resultado es:", resultado)

# EJERCICIO 3: pedí el total de la cuenta (con decimales),
# calculá el 10% de propina y mostrá cuánto dejar.


# EJERCICIO 4: pedí la edad.
# 13 o más: "Podés ver la película"
# Menos de 13: "No tenés la edad suficiente"


# EJERCICIO 5: completá los ___ para aceptar "VERDE", "  Verde  ", etc.
color = input("¿De qué color es el pasto? ").___().___()

if color == "verde":
    print("¡Correcto!")
else:
    print("Incorrecto, era verde.")

# EJERCICIO 6: desafío final
# Pedí un usuario (sin espacios a los costados) y una contraseña.
# Con 8 caracteres o más: "Cuenta creada con éxito para [usuario]"
# Sino: "La contraseña debe tener al menos 8 caracteres"
`
  }
};