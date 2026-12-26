const ID = new URLSearchParams(location.search).get("id") || "01";
const main = document.getElementById("contenido");
const t = obj => obj[IDIOMA]; // texto en el idioma elegido
let LECCION = null;

if (!Progreso.desbloqueada(ID)) {
  crear("p", T.bloqueada, main);
} else {
  const script = document.createElement("script");
  script.src = "lecciones/" + ID + ".js";
  script.onload = mostrar;
  script.onerror = () => crear("p", T.pronto, main);
  document.body.appendChild(script);
}

// Fila = contenido a la izquierda, dato curioso al costado
function fila(dato) {
  const f = crear("section", "", main);
  f.className = "fila";
  const cuerpo = crear("div", "", f);
  if (dato) {
    const aside = crear("aside", "", f);
    if (dato.imagen) crear("img", "", aside).src = dato.imagen;
    crear("h3", t(dato.titulo), aside);
    crear("p", t(dato.texto), aside);
  }
  return cuerpo;
}

function mostrar() {
  crear("h1", ID + " · " + t(LECCION.titulo), main);

  LECCION.secciones.forEach(s => {
    const c = fila(s.dato);
    crear("h2", t(s.titulo), c);
    crear("p", t(s.texto), c);
    crear("pre", "", c).appendChild(crear("code", s.codigo));
  });

  // Ejemplo ejecutable
  const ej = fila();
  crear("h2", T.ejemplo, ej);
  const demo = crearConsola(ej, ID + "-ejemplo", LECCION.ejemplo);
  crear("button", T.ejecutar, demo.botones).onclick = () => ejecutar(demo);
  crear("button", T.detener, demo.botones).onclick = () => detener(demo);

  // Desafío
  const desafios = LECCION.desafios || [LECCION.desafio];
  desafios.forEach((d, n) => {
  const c = fila(d.dato);
  crear("h2", d.titulo ? t(d.titulo) : T.desafio, c);
  crear("p", t(d.consigna), c);
  const consola = crearConsola(c, ID + "-desafio" + (n || ""), d.codigo);
  if (d.tipo === "comentarios") {
    // No ejecuta nada: compara lo escrito después de cada #
    crear("button", T.revisar, consola.botones).onclick = () => {
      const lineas = consola.editor.value.split("\n")
        .filter(l => /^\s*(variable_\d\s*=|print\()/.test(l));
      consola.terminal.textContent = d.respuestas.map((validas, i) => {
        const escrito = (lineas[i] || "").split("#").slice(1).join("#").trim().replace(/^["']|["']$/g, "");
        const ok = validas.includes(escrito);
        return (i + 1) + ". " + (ok ? "✔ " + T.bien : "✘ " + T.mal);
      }).join("\n");
    };
  } else if (d.tipo === "completar") {
    const run = crear("button", T.ejecutar, consola.botones);
    run.hidden = true; // aparece cuando está todo bien
    run.onclick = () => ejecutar(consola);
    crear("button", T.revisar, consola.botones).onclick = () => {
      const mal = revisar(consola.editor.value, d.solucion);
      run.hidden = mal.length > 0;
      consola.terminal.textContent = mal.length
        ? mal.map(n => "✘ " + (IDIOMA === "es" ? "Ejercicio " : "Exercise ") + n + ": " + T.mal).join("\n")
        : "✔ " + T.bien;
    };
  } else {
    crear("button", T.ejecutar, consola.botones).onclick = () => ejecutar(consola);
    crear("button", T.detener, consola.botones).onclick = () => detener(consola);
  }
  });

  // Botón Listo: marca la lección y avanza
  const fin = crear("p", "", main);
  crear("button", IDIOMA === "es" ? "¡Listo!" : "Done!", fin).onclick = () => {
    Progreso.completar(ID);
    const pendiente = LISTA.find(l => !Progreso.datos.completadas.includes(l[0]));
    if (!pendiente) { location.href = "final.html"; return; }
    // Va a la siguiente; si era la última, a la primera que falte
    const sig = LISTA[LISTA.findIndex(l => l[0] === ID) + 1] || pendiente;
    location.href = "leccion.html?id=" + sig[0];
  };
}

// Compara línea por línea con la solución y devuelve los ejercicios con errores
function revisar(escrito, solucion) {
  function separar(codigo) {
    const bloques = {};
    let n = 0;
    codigo.split("\n").forEach(linea => {
      const titulo = linea.match(/^# EJERCICIO (\d+)/);
      if (titulo) n = titulo[1];
      const esComentario = linea.trim().startsWith("#") && !linea.startsWith("# Respuesta");
      if (!n || !linea.trim() || esComentario) return;
      // Antes del # importa todo (también los espacios); después, no las mayúsculas ni comillas
      const i = linea.indexOf("#");
      const parte = i < 0 ? linea : linea.slice(0, i);
      const resp = i < 0 ? "" : linea.slice(i + 1).toLowerCase().replace(/["'.]/g, "").trim();
      (bloques[n] = bloques[n] || []).push(parte.trimEnd().replace(/'/g, '"') + "|" + resp);
    });
    return bloques;
  }
  const a = separar(escrito), b = separar(solucion);
  return Object.keys(b).filter(n => String(a[n]) !== String(b[n]));
}