// Cada personaje tiene su personalidad. Editá los textos acá.
const PERSONAJES = {
  sir:   { nombre: "Python", img: "img/personaje1.png", titulo: { es: "En otras palabras", en: "In other words" } },
  lupo:  { nombre: "Lobo", img: "img/personaje2.png", titulo: { es: "Dato curioso", en: "Fun fact" } },
  michi: { nombre: "Gatito", img: "img/personaje3.png", titulo: { es: "Miau-mento", en: "Meow moment" } }
};
const COMENTARIOS = {
 "01": [
  [
   "sir",
   "Una variable es un frasco con etiqueta: cambiás lo de adentro y la etiqueta queda.",
   "A variable is a labelled jar: swap what's inside, the label stays."
  ],
  [
   "lupo",
   "Python apareció en 1991. ¡Es más viejo que muchos aventureros!",
   "Python came out in 1991. Older than many adventurers!"
  ],
  [
   "michi",
   "Llamé a mi variable 'gato'. Ahora no me hace caso.",
   "I named my variable 'cat'. Now it ignores me."
  ]
 ],
 "02": [
  [
   "sir",
   "Un operador lógico es un guardia: and pide las dos llaves, or se conforma con una.",
   "A logical operator is a guard: and wants both keys, or takes either one."
  ],
  [
   "lupo",
   "En Python, True vale 1 y False vale 0. True + True da 2.",
   "In Python, True counts as 1 and False as 0. True + True is 2."
  ],
  [
   "michi",
   "¿Tengo hambre or tengo sueño? True. Siempre True.",
   "Am I hungry or sleepy? True. Always True."
  ]
 ],
 "03": [
  [
   "sir",
   "Un if es una bifurcación del pasillo: solo caminás por uno de los lados.",
   "An if is a fork in the corridor: you only walk one way."
  ],
  [
   "lupo",
   "La sangría en Python no es adorno: es parte del lenguaje.",
   "Indentation in Python isn't decoration: it's part of the language."
  ],
  [
   "michi",
   "if hay_atun: despertar(). else: seguir_durmiendo().",
   "if tuna: wake_up(). else: keep_sleeping()."
  ]
 ],
 "04": [
  [
   "sir",
   "input() es el programa haciéndote una pregunta y esperando con paciencia.",
   "input() is the program asking you something and waiting patiently."
  ],
  [
   "lupo",
   "Aunque escribas 7, input() te entrega el texto '7'.",
   "Even if you type 7, input() hands you the text '7'."
  ],
  [
   "michi",
   "Me preguntó la edad. Escribí 'miau'. int() no lo tomó bien.",
   "It asked my age. I typed 'meow'. int() didn't take it well."
  ]
 ],
 "05": [
  [
   "sir",
   "while: seguí mientras haya monstruos. for: revisá cada cofre, uno por uno.",
   "while: keep going while there are monsters. for: check every chest, one by one."
  ],
  [
   "lupo",
   "'Loop' también es el nombre de un rizo o bucle de cuerda.",
   "'Loop' is also the word for a curl of rope."
  ],
  [
   "michi",
   "Perseguir mi cola es un while True. Nadie puso el break.",
   "Chasing my tail is a while True. Nobody added the break."
  ]
 ],
 "06": [
  [
   "sir",
   "Una lista es una mochila con bolsillos numerados desde el cero.",
   "A list is a backpack with pockets numbered from zero."
  ],
  [
   "lupo",
   "sort() ordena la misma lista y no devuelve una nueva.",
   "sort() reorders the list itself and returns no new one."
  ],
  [
   "michi",
   "Mi lista de tareas: ['dormir', 'dormir', 'tirar un vaso'].",
   "My to-do list: ['nap', 'nap', 'knock a glass over']."
  ]
 ],
 "07": [
  [
   "sir",
   "Una función es un hechizo: lo escribís una vez y lo lanzás cuando quieras.",
   "A function is a spell: write it once, cast it whenever."
  ],
  [
   "lupo",
   "Si no hay return, la función devuelve None.",
   "With no return, a function gives back None."
  ],
  [
   "michi",
   "def alimentar_gato(): pass. Esto es inaceptable.",
   "def feed_cat(): pass. This is unacceptable."
  ]
 ],
 "08": [
  [
   "sir",
   "Un diccionario es un fichero: pedís por el nombre, no por el número.",
   "A dictionary is a card file: ask by name, not by number."
  ],
  [
   "lupo",
   "Desde Python 3.7, los diccionarios recuerdan el orden de carga.",
   "Since Python 3.7, dictionaries remember insertion order."
  ],
  [
   "michi",
   "michi['vidas'] = 7. No toquen esa clave.",
   "cat['lives'] = 7. Don't touch that key."
  ]
 ],
 "09": [
  [
   "sir",
   "Partí cada actividad en pasos chicos y probá uno por vez.",
   "Split each activity into small steps and test one at a time."
  ],
  [
   "lupo",
   "Leer el último renglón del error suele decirte qué pasó.",
   "The last line of an error usually tells you what happened."
  ],
  [
   "michi",
   "Si todo falla, hacé como yo: una siesta y volvés.",
   "If all else fails, do as I do: nap, then retry."
  ]
 ]
};
