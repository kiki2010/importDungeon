// Corre Python aparte para que un bucle infinito no congele la página
importScripts("https://cdn.jsdelivr.net/pyodide/v0.27.7/full/pyodide.js");

const PREPARAR = `
import io, json, random, traceback, contextlib

class Pausa(BaseException):
    pass

class Salida(io.StringIO):
    def write(self, texto):
        if self.tell() > 20000:
            raise OverflowError("Demasiada salida / Too much output")
        return super().write(texto)

def correr(codigo, respuestas_json):
    pendientes = json.loads(respuestas_json)
    salida = Salida()
    def pedir(mensaje=""):
        salida.write(str(mensaje))
        if not pendientes:
            raise Pausa()
        r = pendientes.pop(0)
        salida.write(r + "\\n")
        return r
    falta = error = False
    random.seed(1)
    with contextlib.redirect_stdout(salida):
        try:
            exec(compile(codigo, "programa.py", "exec"), {"__name__": "__main__", "input": pedir})
        except Pausa:
            falta = True
        except BaseException:
            error = True
            detalle = traceback.format_exc(limit=-1)
    texto = salida.getvalue() + (detalle if error else "")
    return json.dumps({"texto": texto, "falta": falta})
`;

const listo = loadPyodide().then(py => { py.runPython(PREPARAR); return py; });

onmessage = async ({ data }) => {
  try {
    const py = await listo;
    const correr = py.globals.get("correr");
    postMessage(JSON.parse(correr(data.codigo, JSON.stringify(data.respuestas))));
  } catch (e) {
    postMessage({ texto: String(e), falta: false, fallo: true });
  }
};
