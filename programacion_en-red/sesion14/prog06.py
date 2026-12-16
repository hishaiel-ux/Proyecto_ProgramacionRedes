import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from ttkbootstrap.widgets import Tableview
import csv


app = ttk.App()

contact = ttk.Labelframe(app, text="Conexion", padding=12)
contact.pack(fill=X, padx=10, pady=10)

ttk.Label(contact, text="IP", font = ("Aptos", 18)).pack(anchor=W)
ttk.Entry(contact).pack(fill=X)
ttk.Label(contact, text="Puerto",font = ("Aptos", 18)).pack(anchor=W)
ttk.Entry(contact).pack(fill=X)
ttk.Button(contact, text="Conectar").pack()

##datos
datos_frame = ttk.Labelframe(app, text="datos", padding=12)
datos_frame.pack(fill=X, padx=10, pady=10)

with open ("base_datos.csv", "r", encoding="UTF-8", newline="") as archivo:
    bd= csv.reader (archivo)
    db_list = list(bd)
    encabezados= db_list[0:]
    datos = db_list[1:]

table = Tableview(
    datos_frame,
    coldata=encabezados,
    rowdata=datos,
    bootstyle="primary",
)
table.pack(fill="both", expand=True, padx=10, pady=10)
#1 COLUMNA IP, 2 COLUMNA HORA, 3 COLUMNA RESTO
#127.0.0.1 - frank [10/Oct/2000:13:55:36 -0700] "GET /apache_pb.gif HTTP/1.0" 200 2326   
app.mainloop()