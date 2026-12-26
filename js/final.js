// Página final: acá va a ir el jueguito
(function () {
  const main = document.getElementById("contenido");
  const es = IDIOMA === "es";
  const faltan = LISTA.filter(l => !Progreso.datos.completadas.includes(l[0]));
  if (faltan.length) {
    crear("p", (es ? "Todavía te faltan: " : "Still missing: ") + faltan.map(l => l[0]).join(", "), main);
    return;
  }
  crear("h1", es ? "¡Completaste la mazmorra!" : "You cleared the dungeon!", main);
  const juego = crear("div", es ? "Jueguito en construcción." : "Game under construction.", main);
  juego.id = "juego";
})();