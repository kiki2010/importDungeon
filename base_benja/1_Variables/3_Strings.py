"""Es una cadena de caracteres dentro de comillas, se los pueden
asignar a variales o no, en una cadena cada caracter cuenta, los espacios, las
mayusculas y minusculas"""

#Comillas simples

variable_1 = 'Hello world'

#Comillas dobles

variable_2 = "Hello world"

#Comillas dobles triples: periten hacer un mismo streng en distintas lineas

variable_3 = """Hello
                World"""



"""Las cadenas de caracteres pueden sufrir modificaciones con distintos comandos"""

variable_4 = 'Hello World'

#.lower(): convierte toda la cadena en minusculas

print(variable_4.lower())

#.upper(): convierte toda la cadena en mayusculas

print(variable_4.upper())

#.replace(): remplaza una parte del texto por otra que indiquemos

print(variable_4.replace('Hello', 'Good bye'))

#.count(): cuenta cuantas veces aparece un caracter que indiquemos en la cadena

print(variable_4.count('l'))

#.find(): indica la posicion de la primera letra que le indiquemos arrancando desde 0

print(variable_4.find('r'))

#.split(): Divide la cadena en indices de una lista a partir del caracter que le indiquemos

print(variable_4.split(' '))