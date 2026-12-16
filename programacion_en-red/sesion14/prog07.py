import ttkbootstrap as ttk
from ttkbootstrap.widgets import Tableview

app = ttk.App()

encabezados = ["IP", "Hora", "Datos"]
filas = []

with open ("apache.log", "r", encoding="UTF-8", newline="") as archivo:
    for linea in archivo:
        linea = linea.strip()
        if linea == "":
            continue
        ip = linea.split(" ")[0]
        hora = linea.split("[")[1].split("]")[0]
        datos = linea.split("] ", 1)[1]
        filas.append([ip, hora, datos])

table = Tableview(
    app,
    coldata=encabezados,
    rowdata=filas,
    bootstyle="primary",
)
table.pack(fill="both", expand=True, padx=10, pady=10)

app.mainloop()