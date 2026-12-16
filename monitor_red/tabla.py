# Panel del administrador: ventana con la tabla de equipos (ttkbootstrap).
# Es un programa aparte, cliente de la API REST del servidor; cada 2 segundos
# pide los datos por HTTP. Puede ejecutarse en cualquier equipo de la red.
#   python tabla.py
import requests
import ttkbootstrap as ttk
from ttkbootstrap.widgets.tableview import Tableview

API = "http://192.168.56.1:5000/api"

COLUMNAS = ["Nombre", "IP", "Sistema operativo", "Estado", "Servicios",
            "Último reporte", "Espera (s)"]


def obtener_filas(maquinas):
    filas = []
    for nombre in maquinas:
        maquina = maquinas[nombre]
        servicios = ""
        for servicio in maquina["servicios"]:
            servicios = servicios + f"{servicio['puerto']}/{servicio['nombre']} "
        filas.append([nombre, maquina["ip"], maquina["so"], maquina["estado"],
                      servicios, maquina["ultimo_reporte"], maquina["espera"]])
    return filas


def consultar_api():
    # Dos peticiones GET; si el servidor no responde se devuelve None
    try:
        maquinas = requests.get(API + "/maquinas", timeout=1).json()
        eventos = requests.get(API + "/eventos", timeout=1).json()
    except requests.RequestException:
        return None, None
    return maquinas, eventos


def mostrar():
    ventana = ttk.Window(title="Monitor de red - Panel del administrador", themename="flatly")
    ventana.geometry("1100x550")

    ttk.Label(ventana, text="Equipos de la red 192.168.56.0/24",
              font=("", 14, "bold")).pack(pady=10)
    conexion = ttk.Label(ventana, text="")
    conexion.pack()

    tabla = Tableview(ventana, coldata=COLUMNAS, rowdata=[], autofit=True, height=8)
    tabla.pack(fill="both", expand=True, padx=10)

    ttk.Label(ventana, text="Últimos eventos", font=("", 11, "bold")).pack(pady=5)
    lista_eventos = ttk.Text(ventana, height=8)
    lista_eventos.pack(fill="x", padx=10, pady=(0, 10))

    def actualizar():
        maquinas, eventos = consultar_api()
        if maquinas is None:
            conexion.config(text="Sin conexión con el servidor " + API, bootstyle="danger")
        else:
            conexion.config(text="Conectado a " + API, bootstyle="success")
            tabla.delete_rows()
            tabla.insert_rows("end", obtener_filas(maquinas))
            tabla.load_table_data()

            lista_eventos.delete("1.0", "end")
            for evento in eventos[-10:]:
                lista_eventos.insert("1.0", evento + "\n")   # el más reciente arriba

        ventana.after(2000, actualizar)   # se vuelve a llamar en 2 segundos

    actualizar()
    ventana.mainloop()


mostrar()
