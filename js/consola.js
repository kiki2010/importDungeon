// Editor + terminal. input() funciona así: cuando falta una respuesta, el programa
// se pausa, se la pedimos al usuario y se vuelve a ejecutar con las respuestas juntadas.
let worker = null;

function crearConsola(contenedor, clave, codigoInicial) {
  const fila = crear("div", "", contenedor);
  const editor = crear("textarea", "", fila);
  editor.rows = 14;
  editor.spellcheck = false;
  editor.value = Progreso.datos.codigo[clave] ?? codigoInicial;
  editor.oninput = () => { Progreso.datos.codigo[clave] = editor.value; Progreso.guardar(); };
  editor.onkeydown = e => { // TAB escribe 4 espacios
    if (e.key !== "Tab" || e.shiftKey) return;
    e.preventDefault();
    editor.setRangeText("    ", editor.selectionStart, editor.selectionEnd, "end");
    editor.oninput();
  };
  const botones = crear("p", "", fila);
  const terminal = crear("pre", "", fila);
  terminal.className = "terminal";
  const entrada = crear("input", "", fila);
  entrada.placeholder = T.respuesta;
  entrada.hidden = true;
  return { editor, botones, terminal, entrada };
}

function ejecutar(consola, respuestas = [], codigo = consola.editor.value) {
  detener();
  const { terminal, entrada } = consola;
  entrada.hidden = true;
  if (!respuestas.length) terminal.textContent = T.cargando;
  const actual = worker = new Worker("js/python-worker.js");
  actual.onerror = () => { terminal.textContent = T.falta; };
  actual.onmessage = ({ data }) => {
    terminal.textContent = data.fallo ? T.falta + "\n" + data.texto : data.texto;
    actual.terminate();
    if (!data.falta) return;
    entrada.hidden = false;
    entrada.value = "";
    entrada.focus();
    entrada.onkeydown = e => {
      if (e.key === "Enter") ejecutar(consola, [...respuestas, entrada.value], codigo);
    };
  };
  actual.postMessage({ codigo, respuestas });
}

function detener(consola) {
  if (worker) worker.terminate();
  if (consola) { consola.terminal.textContent = T.detenido; consola.entrada.hidden = true; }
}