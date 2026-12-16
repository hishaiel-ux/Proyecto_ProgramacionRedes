import tkinter as tk


def cerrar():
    ventana.destroy()


ventana = tk.Tk()

ventana.title("Programación en Red")
ventana.geometry("600x300")
ventana.resizable(False, False)

titulo = tk.Label(
    ventana,
    text="¡Bienvenidos a Programación en Red!",
    font=("Arial", 20, "bold")
)
titulo.pack(pady=(60, 15))

mensaje = tk.Label(
    ventana,
    text="Ingeniería en Ciberseguridad e Infraestructura de Cómputo",
    font=("Arial", 11)
)
mensaje.pack(pady=5)

profesor = tk.Label(
    ventana,
    text="Dr. Juan Manuel Gutiérrez Méndez",
    font=("Arial", 11)
)
profesor.pack(pady=5)

boton_cerrar = tk.Button(
    ventana,
    text="Cerrar",
    command=cerrar,
    width=12
)
boton_cerrar.pack(pady=25)

ventana.mainloop()