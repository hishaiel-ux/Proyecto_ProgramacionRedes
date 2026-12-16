import ttkbootstrap as ttk
import csv
from ttkbootstrap.widgets import Tableview

app = ttk.App()

with open ("base_datos.csv", "r", encoding="UTF-8", newline="") as archivo:
    bd= csv.reader (archivo)
    datos = list(bd)
    #print (bd)
    for datos in bd :
        print (datos)

table = Tableview(
    app,
    coldata=datos[0:],
    rowdata=datos[1:],
    bootstyle="primary",
)
table.pack(fill="both", expand=True, padx=10, pady=10)

app.mainloop()