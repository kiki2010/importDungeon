const Progreso = {
  datos: { idioma: "es", completadas: [], codigo: {} },
  cargar() {
    try { Object.assign(this.datos, JSON.parse(localStorage.getItem("pyquest"))); } catch (e) {}
  },
  guardar() {
    try { localStorage.setItem("pyquest", JSON.stringify(this.datos)); } catch (e) {}
  },
  completar(id) {
    if (!this.datos.completadas.includes(id)) this.datos.completadas.push(id);
    this.guardar();
  },
  desbloqueada(id) {
    return true; // se puede entrar a cualquier lección
  }
};
Progreso.cargar();