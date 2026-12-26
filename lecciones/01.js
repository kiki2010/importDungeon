LECCION = {
  titulo: { es: "Variables", en: "Variables" },
  secciones: [
    { titulo: { es: "¿Qué es una variable?", en: "What is a variable?" },
      texto: { es: "Es una caja con nombre donde se guarda información. El nombre no puede empezar con un número ni tener espacios. Hay 4 tipos básicos: int (enteros), float (decimales), str (texto entre comillas) y bool (True o False).",
               en: "A named box that stores information. The name can't start with a number or contain spaces. There are 4 basic types: int (whole numbers), float (decimals), str (text in quotes) and bool (True or False)." },
      codigo: `variable_1 = 12             # int
variable_2 = 3.14           # float
variable_3 = 'Hello world'  # str
variable_4 = True           # bool
print(variable_3)`,
      dato: { titulo: { es: "Dato curioso", en: "Fun fact" },
        texto: { es: "Python se llama así por el grupo de humor Monty Python, no por la serpiente.", en: "Python is named after the comedy group Monty Python, not the snake." } } },
    { titulo: { es: "Operadores matemáticos", en: "Math operators" },
      texto: { es: "Los números pueden interactuar entre sí: suma, resta, multiplicación, división, resto (%), división entera (//) y potencia (**).",
               en: "Numbers can interact: add, subtract, multiply, divide, remainder (%), floor division (//) and power (**)." },
      codigo: `print(4 + 8)    # 12
print(5 - 2)    # 3
print(2 * 4)    # 8
print(8 / 2)    # 4.0
print(10 % 3)   # 1
print(8 // 3)   # 2
print(4 ** 3)   # 64` },
    { titulo: { es: "Strings", en: "Strings" },
      texto: { es: "Una cadena de texto va entre comillas simples, dobles o triples (para varias líneas). Cada carácter cuenta, incluidos espacios y mayúsculas.",
               en: "A string goes in single, double or triple quotes (for several lines). Every character counts, including spaces and capitals." },
      codigo: `texto = 'Hello World'
print(texto.lower())        # hello world
print(texto.upper())        # HELLO WORLD
print(texto.replace('Hello', 'Good bye'))
print(texto.count('l'))     # 3
print(texto.find('r'))      # 8
print(texto.split(' '))     # ['Hello', 'World']`,
      dato: { titulo: { es: "Ojo", en: "Watch out" },
        texto: { es: "Python cuenta desde 0: la primera letra está en la posición 0.", en: "Python counts from 0: the first letter is at position 0." } } }
  ],
  ejemplo: `nombre = 'Aventurero'
vidas = 3
print('Hola', nombre.upper())
print('Vidas:', vidas)`,
  desafio: {
    tipo: "comentarios",
    consigna: { es: "Sin ejecutar nada: escribí después de cada # el tipo de variable (int, float, str, bool) o lo que mostraría cada print. Ojo con cada carácter.",
                en: "Without running anything: after each # write the variable type (int, float, str, bool) or what each print would show. Check every character." },
    codigo: `variable_1 = 14   #
variable_2 = """casas de cordoba"""   #
variable_3 = 'True'   #
variable_4 = False   #
variable_5 = 543.901   #
variable_6 = "19"   #

variable_str = 'viajando a Brasil'

print(variable_str.count('a'))   #
print(variable_str.find('j'))   #
print(variable_str.upper())   #
print(variable_str.replace('brazil', 'Argentina'))   #
print(variable_str.count('e'))   #`,
    // Una lista de respuestas válidas por línea, en orden
    respuestas: [["int"], ["str"], ["str"], ["bool"], ["float"], ["str"],
      ["4"], ["3"], ["VIAJANDO A BRASIL"], ["viajando a Brasil"], ["0"]]
  }
};
