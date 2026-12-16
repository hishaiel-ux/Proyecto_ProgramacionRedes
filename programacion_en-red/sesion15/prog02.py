import json
import ttkbootstrap as ttk
from ttkbootstrap.constants import *

def cargar_datos():
    try:
        with open("archivo.json", "r", encoding="UTF-8") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        print("Error: El archivo 'archivo.json' no fue encontrado.")
        return {}
    except json.JSONDecodeError as e:
        print(f"Error al leer el archivo JSON: {e}")
        return {}

equipos = cargar_datos()

app = ttk.App(title="Visor de Equipos de Red", themename="flatly")
app.geometry("500x550")

# Encabezado
header = ttk.Frame(app, padding=10, bootstyle="primary")
header.pack(fill=X)
ttk.Label(
    header, 
    text="Especificaciones de Equipos", 
    font=("Helvetica", 14, "bold"), 
    bootstyle="inverse-primary"
).pack()

# Selector de equipo
frame_control = ttk.Frame(app, padding=15)
frame_control.pack(fill=X)

ttk.Label(frame_control, text="Selecciona un equipo:", font=("Helvetica", 10)).pack(side=LEFT, padx=5)

ls_equipo = ttk.StringVar()
combo_equipos = ttk.Combobox(
    frame_control, 
    textvariable=ls_equipo, 
    values=list(equipos.keys()), 
    state="readonly"
)
combo_equipos.pack(side=LEFT, padx=5)

# Contenedor dinámico de información
frame_info = ttk.LabelFrame(app, text="Características", padding=15)
frame_info.pack(fill=BOTH, expand=True, padx=15, pady=10)

def mostrar_caracteristicas(event=None):
    # Limpiar elementos del selector anterior
    for widget in frame_info.winfo_children():
        widget.destroy()
        
    equipo_seleccionado = ls_equipo.get()
    datos = equipos.get(equipo_seleccionado, {})
    
    if not datos:
        ttk.Label(frame_info, text="No hay información disponible para este equipo.").pack()
        return

    # Renderizar cada atributo del equipo
    for clave, valor in datos.items():
        row_frame = ttk.Frame(frame_info)
        row_frame.pack(fill=X, pady=3)
        
        # Formatear listas a cadenas legibles separadas por comas
        if isinstance(valor, list):
            valor_txt = ", ".join(map(str, valor))
        elif isinstance(valor, bool):
            valor_txt = "Sí" if valor else "No"
        else:
            valor_txt = str(valor)
            
        ttk.Label(
            row_frame, 
            text=f"{clave.replace('_', ' ')}:", 
            font=("Helvetica", 9, "bold"), 
            width=20, 
            anchor=W
        ).pack(side=LEFT)
        
        ttk.Label(row_frame, text=valor_txt, anchor=W).pack(side=LEFT, fill=X, expand=True)

# Vincular la selección del Combobox con la función de actualización
combo_equipos.bind("<<ComboboxSelected>>", mostrar_caracteristicas)

app.mainloop()