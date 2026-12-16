import ttkbootstrap as ttk

def enviar():
    print("Obteniendo la informacion del servidor")
    mi_ip = ip_entry.get()
    print(f"La ip seleccionada fue {mi_ip}")
    mi_puerto= puerto_entry.get()
    print(f"La ip seleccionada fuehu87 {mi_puerto}")
    respuesta = cliente.recv(1024).decode("utf-8").strip()


ventana = ttk.Window(themename="united")
ventana.title("Inventario")
ventana.geometry("800x620")
etiqueta = ttk.Label(ventana, text="Inventario de equipos",
                     font=("Aptos", 24))
etiqueta2= ttk.Label(ventana, text="Otra etiqueta", 
                     font=("Arial", 24))
etiqueta.pack(pady= 30)
etiqueta2.pack(pady= 20)
##Datos de conexion
ip = ttk.Label(ventana, text = "IP", font=("Aptos", 12))
ip.pack()

ip_entry = ttk.Entry()
ip_entry.pack()



puerto = ttk.Label(ventana, text = "Puerto", font=("Aptos", 12))
puerto.pack()

puerto_entry = ttk.Entry()
puerto_entry.pack()

enviar_boton = ttk.Button(ventana, text="Enviar", command=enviar)
enviar_boton.pack()

ventana.mainloop()

    