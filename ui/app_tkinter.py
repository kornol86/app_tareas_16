import tkinter as tk
from tkinter import messagebox

class App(tk.Tk):
    def __init__(self, servicio):
        super().__init__()
        self.servicio = servicio

        self.title("Lista de Tareas")
        self.geometry("500x400")
        self.config(bg="#f4f6f9")

        self.crear_widgets()
        self.bind_eventos()

    # =========================
    # UI
    # =========================
    def crear_widgets(self):
        titulo = tk.Label(self,
                          text="Lista de Tareas",
                          font=("Segoe UI", 18, "bold"),
                          bg="#f4f6f9")
        titulo.pack(pady=10)

        self.entry_tarea = tk.Entry(self, width=40, font=("Segoe UI", 10))
        self.entry_tarea.pack(pady=5)
        self.entry_tarea.focus()

        frame_btn = tk.Frame(self, bg="#f4f6f9")
        frame_btn.pack(pady=10)

        tk.Button(frame_btn, text="Agregar",
                  command=self.agregar_tarea,
                  bg="#2e7d32", fg="white",
                  width=10).grid(row=0, column=0, padx=5)

        tk.Button(frame_btn, text="Completar",
                  command=self.completar_tarea,
                  bg="#1565c0", fg="white",
                  width=10).grid(row=0, column=1, padx=5)

        tk.Button(frame_btn, text="Eliminar",
                  command=self.eliminar_tarea,
                  bg="#c62828", fg="white",
                  width=10).grid(row=0, column=2, padx=5)

        self.lista = tk.Listbox(self, width=50, height=12, font=("Segoe UI", 10))
        self.lista.pack(pady=10)

    # =========================
    # EVENTOS DE TECLADO
    # =========================
    def bind_eventos(self):
        self.bind("<Return>", lambda e: self.agregar_tarea())
        self.bind("<c>", lambda e: self.completar_tarea())
        self.bind("<C>", lambda e: self.completar_tarea())
        self.bind("<Delete>", lambda e: self.eliminar_tarea())
        self.bind("<d>", lambda e: self.eliminar_tarea())
        self.bind("<Escape>", lambda e: self.destroy())

    # =========================
    # FUNCIONES
    # =========================
    def agregar_tarea(self):
        texto = self.entry_tarea.get()

        if texto:
            self.servicio.agregar_tarea(texto)
            self.entry_tarea.delete(0, tk.END)
            self.actualizar_lista()
        else:
            messagebox.showwarning("Aviso", "Ingrese una tarea")

    def completar_tarea(self):
        id_tarea = self.obtener_id_seleccionado()

        if id_tarea is not None:
            self.servicio.completar_tarea(id_tarea)
            self.actualizar_lista()
        else:
            messagebox.showwarning("Aviso", "Seleccione una tarea")

    def eliminar_tarea(self):
        id_tarea = self.obtener_id_seleccionado()

        if id_tarea is not None:
            confirmar = messagebox.askyesno("Confirmar", "¿Eliminar tarea?")
            if confirmar:
                self.servicio.eliminar_tarea(id_tarea)
                self.actualizar_lista()
        else:
            messagebox.showwarning("Aviso", "Seleccione una tarea")

    def actualizar_lista(self):
        self.lista.delete(0, tk.END)

        for tarea in self.servicio.listar_tareas():
            if tarea.completada:
                texto = f"✔ {tarea.descripcion}"
            else:
                texto = f"✖ {tarea.descripcion}"

            self.lista.insert(tk.END, texto)

    def obtener_id_seleccionado(self):
        seleccion = self.lista.curselection()

        if seleccion:
            index = seleccion[0]
            return self.servicio.listar_tareas()[index].id

        return None