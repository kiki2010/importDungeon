const IDIOMA = Progreso.datos.idioma;
const T = TEXTOS[IDIOMA];

// Crea un elemento HTML: crear("p", "hola", contenedor)
function crear(etiqueta, texto, padre) {
  const el = document.createElement(etiqueta);
  if (texto) el.textContent = texto;
  if (padre) padre.appendChild(el);
  return el;
}

(function () {
  document.documentElement.lang = IDIOMA;
  const nav = document.getElementById("nav");
  crear("strong", "importDungeon ", nav);
  crear("small", "by Club STEAM ", nav);
  crear("a", T.home, nav).href = "index.html";
  const menu = crear("details", "", nav);
  crear("summary", T.lecciones, menu);
  LISTA.forEach(([id, es, en]) => {
    const a = crear("a", id + " · " + (IDIOMA === "es" ? es : en), crear("div", "", menu));
    if (Progreso.desbloqueada(id)) a.href = "leccion.html?id=" + id;
    else a.textContent += "";
  });
  ["es", "en"].forEach(codigo => {
    crear("button", codigo.toUpperCase(), nav).onclick = () => {
      Progreso.datos.idioma = codigo;
      Progreso.guardar();
      location.reload();
    };
  });

  document.querySelectorAll("[data-texto]").forEach(el => el.textContent = T[el.dataset.texto]);

  const comenzar = document.getElementById("comenzar");
  if (comenzar) {
    const pendiente = LISTA.find(l => !Progreso.datos.completadas.includes(l[0])) || LISTA[0];
    comenzar.href = "leccion.html?id=" + pendiente[0];
  }
})();
