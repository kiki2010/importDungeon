// Juego final: recorré la mazmorra, derrotá los 5 bugs y abrí el cofre
(function () {
  const main = document.getElementById("contenido");
  const es = IDIOMA === "es";
  const L = (a, b) => (es ? a : b);
  const probar = new URLSearchParams(location.search).has("probar"); // final.html?probar
  const faltan = LISTA.filter(l => !Progreso.datos.completadas.includes(l[0]));
  if (faltan.length && !probar) {
    crear("p", L("Todavía te faltan: ", "Still missing: ") + faltan.map(l => l[0]).join(", "), main);
    return;
  }

  // # pared, H héroe, B bug, C cofre
  const MAPA = [
    "###########",
    "#H..#....B#",
    "#.#.#.###.#",
    "#.#B..#...#",
    "#.###.#.#.#",
    "#...#...#B#",
    "###.#.#.#.#",
    "#B....#B.C#",
    "###########"
  ];
  // [código, respuesta correcta, incorrecta, incorrecta]
  const PREGUNTAS = [
    ['print(10 // 3)', "3", "3.33", "1"],
    ['print(len("calabozo"))', "8", "7", "9"],
    ['cofres = [4, 8, 15]\nprint(cofres[-1])', "15", "4", "Error"],
    ['for i in range(3):\n    print(i)', "0 1 2", "1 2 3", "0 1 2 3"],
    ['heroe = {"vida": 100}\nheroe["vida"] -= 30\nprint(heroe["vida"])', "70", "30", "100"]
  ];

  crear("h1", L("La mazmorra final", "The final dungeon"), main);
  const zona = crear("div", "", main);
  zona.id = "juego";
  let heroe, pos, vidas, bugs, mapa, pregunta, terminado;

  function elegir() {
    heroe = null;
    zona.textContent = "";
    crear("p", L("Elegí tu héroe:", "Choose your hero:"), zona);
    [1, 2, 3].forEach(n => {
      const b = crear("button", "", zona);
      const img = crear("img", "", b);
      img.src = "img/personaje" + n + ".png";
      img.alt = L("Héroe ", "Hero ") + n;
      b.onclick = () => empezar(img.src);
    });
  }

  function empezar(img) {
    heroe = img;
    vidas = 3;
    pregunta = null;
    terminado = false;
    bugs = 0;
    mapa = MAPA.map((fila, y) => [...fila].map((c, x) => {
      if (c === "H") { pos = { x, y }; return "."; }
      if (c === "B") bugs++;
      return c;
    }));
    dibujar(L("Usá las flechas, WASD o los botones.", "Use arrows, WASD or the buttons."));
  }

  function dibujar(mensaje) {
    zona.textContent = "";
    crear("p", "❤".repeat(vidas) + "  🐛 " + bugs + L(" por derrotar", " left"), zona);
    const tablero = crear("div", "", zona);
    tablero.className = "tablero";
    mapa.forEach((fila, y) => fila.forEach((c, x) => {
      const celda = crear("div", c === "B" ? "🐛" : c === "C" ? (bugs ? "🔒" : "🧰") : "", tablero);
      celda.className = c === "#" ? "pared" : "piso";
      if (x === pos.x && y === pos.y) crear("img", "", celda).src = heroe;
    }));
    const aviso = crear("p", mensaje, zona);
    aviso.setAttribute("role", "status");

    if (terminado) {
      crear("button", L("Jugar de nuevo", "Play again"), zona).onclick = elegir;
    } else if (pregunta) {
      const caja = crear("div", "", zona);
      crear("p", L("¿Qué muestra este código?", "What does this code print?"), caja);
      crear("pre", pregunta.q[0], caja);
      pregunta.q.slice(1).sort(() => Math.random() - 0.5)
        .forEach(op => crear("button", op, caja).onclick = () => responder(op));
    } else {
      const flechas = crear("div", "", zona);
      flechas.className = "flechas";
      [["▲", 0, -1], ["◀", -1, 0], ["▼", 0, 1], ["▶", 1, 0]].forEach(([s, dx, dy]) =>
        crear("button", s, flechas).onclick = () => mover(dx, dy));
    }
  }

  function mover(dx, dy) {
    if (!heroe || pregunta || terminado) return;
    const x = pos.x + dx, y = pos.y + dy, c = mapa[y][x];
    if (c === "#") return;
    if (c === "B") {
      pregunta = { x, y, q: PREGUNTAS[PREGUNTAS.length - bugs] };
      return dibujar(L("¡Un bug salvaje!", "A wild bug!"));
    }
    if (c === "C" && bugs) return dibujar(L("El cofre está cerrado: quedan bugs.", "The chest is locked: bugs remain."));
    pos = { x, y };
    if (c === "C") {
      terminado = true;
      return dibujar(L("🏆 ¡Encontraste el tesoro! Ya sos Python Dungeon Master.", "🏆 You found the treasure! You're a Python Dungeon Master."));
    }
    dibujar("");
  }

  function responder(op) {
    if (op === pregunta.q[1]) {
      mapa[pregunta.y][pregunta.x] = ".";
      bugs--;
      pregunta = null;
      return dibujar(L("¡Bug eliminado!", "Bug squashed!"));
    }
    vidas--;
    if (!vidas) {
      terminado = true;
      pregunta = null;
      return dibujar(L("Te quedaste sin vidas. ¡A depurar de nuevo!", "Out of lives. Time to debug again!"));
    }
    dibujar(L("Casi... probá otra vez.", "Not quite... try again."));
  }

  document.addEventListener("keydown", e => {
    const d = { arrowup: [0, -1], w: [0, -1], arrowdown: [0, 1], s: [0, 1],
      arrowleft: [-1, 0], a: [-1, 0], arrowright: [1, 0], d: [1, 0] }[e.key.toLowerCase()];
    if (!d || !heroe || terminado) return;
    e.preventDefault();
    mover(...d);
  });

  elegir();
})();
