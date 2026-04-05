from servicios.tarea_servicio import TareaServicio
from ui.app_tkinter import App

if __name__ == "__main__":
    servicio = TareaServicio()
    app = App(servicio)
    app.mainloop()