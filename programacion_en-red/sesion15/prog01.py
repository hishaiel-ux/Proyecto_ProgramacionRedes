import json
with open ("archivo.json", "r", encoding="UTF-8") as archivo:
        equipos = json.load(archivo)

import json
import ttkbootstrap as ttk
from ttkbootstrap.widgets import Tableview
from ttkbootstrap.constants import *

app = ttk.App()
header = ttk.Frame(app, padding=10, bootstyle="primary")
header.pack(fill=X)
ttk.Label(header, text="Equipos", bootstyle="@primary").pack()


with open ("archivo.json", "r", encoding="UTF-8") as archivo:
        equipos = json.load(archivo)

ls_equipo = ttk.StringVar()
ttk.Combobox(app, textvariable=ls_equipo, values=["Switch", "Router", "AP"]).pack(padx=10, pady=10)
ttk.Button(app, text="Use", command=lambda: print(ls_equipo.get()), bootstyle="primary").pack()
def select_equipo():
    header = ttk.Frame(app, padding=10, bootstyle="primary")
    header.pack(fill=X)
    ttk.Label(header, text="Descripcion", bootstyle="@primary").pack()
    opc_equipo.configure(values=cities.get(country.get(), []))
    city_combo = ttk.Combobox(app, textvariable=city, postcommand=city_choices)

app.mainloop()




#print("==============TODOS LOS EQUIPOS==================")
#print(equipos)
##print("-------")
#print(equipos["switch"])
#print(equipos["switch"]["CPU"]["velocidad"])

#print("==========")
#print(equipos["router"])

