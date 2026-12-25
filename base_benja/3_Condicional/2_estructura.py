"""
La estructura de los condicionales (if), se conforman
de 3 partes que se pueden utilizar o no

1-if   significa si
2-elif   significa sino, si
3-else   significa sino
"""

#ejemplos:

"if"

if 20 != 7:
    print('es distinto')

"""Como la pregunta es igual a True, entra en el bloque"""

"else"

if 20 != 20:
    print('es distinto')
else:
    print('no es distinto')

"""Si no se cumple la condicion principal,
osea de que sea False, se ejecuta el else"""

"elif"

if 19 > 1:
    print('Es mayor')
elif 19 == 1:
    print('es igual')
else:
    print('es menor')

"""El elif cumple la funcion de hacer otra pregunta
al codigo, si la primera es False, entonces se ejecuta
la siguiente pregunta"""

"""ultimo dato: para dejar un espacio debajo del 'if', se presioina
el tabulador o TAB para dejar el espacio necesario"""