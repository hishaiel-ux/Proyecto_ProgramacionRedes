import ttkbootstrap as ttk
import socket


def enviar():
    print("Obteniendo la informacion del servidor")
    HOST = ip_entry.get()
    PUERTO = puerto_entry.get()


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



HOST = "127.0.0.1"
PUERTO = 8000


def enviar(cliente, mensaje):
    cliente.sendall((mensaje + "\n").encode("utf-8"))
    respuesta = cliente.recv(1024).decode("utf-8").strip()
    return respuesta


def mostrar_error(respuesta):
    if respuesta == "ERROR,E01":
        print("Error: datos invalidos ERROR,E01")
    elif respuesta == "ERROR,E02":
        print("Error: equipo inexistente. ERROR,E02")
    else:
        print("Respuesta inesperada:", respuesta)


cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)



with cliente:
    cliente.connect((HOST, PUERTO))
    activo = True

    while activo:
        print()
        print("Menu de seleccion")
        print("1. Agregar un equipo nuevo")
        print("2. Consultar equipo por ID")
        print("3. Borrar equipo por ID")
        print("4. Finalizar")
        opcion = input("Seleccione una opcion (1-4): ")

        if opcion == "1":
            print("agregar equipo")
            print("Tipos: SWITCH, ROUTER, ACCESS_POINT")
            tipo = input("Tipo de equipo: ")
            serie = input("Numero de serie: ")
            print("Estados: OPERACIONAL, NO_OPERACIONAL")
            estado = input("Estado: ")
            respuesta = enviar(cliente, "AGREGAR," + tipo + "," + serie + "," + estado)
            campos = respuesta.split(",")
            if campos[0] == "OK":
                print("Equipo agregado con ID:", campos[1])
            else:
                mostrar_error(respuesta)

        elif opcion == "2":
            print("Consultar equipos")
            id_equipo = input("ID del equipo: ")
            respuesta = enviar(cliente, "CONSULTAR," + id_equipo)
            campos = respuesta.split(",")
            if campos[0] == "OK":
                print("Equipo encontrado:")
                print("  ID:", campos[1])
                print("  Tipo:", campos[2])
                print("  Numero de serie:", campos[3])
                print("  Estado:", campos[4])
            else:
                mostrar_error(respuesta)

        elif opcion == "3":
            print("Borrar equipo")
            id_equipo = input("ID del equipo a borrar: ")
            respuesta = enviar(cliente, "BORRAR," + id_equipo)
            if respuesta == "OK,BORRADO":
                print("Equipo eliminado correctamente")
            else:
                mostrar_error(respuesta)

        elif opcion == "4":
            respuesta = enviar(cliente, "FIN")
            if respuesta == "OK,FIN":
                print("Conversacion finalizada.")
            else:
                mostrar_error(respuesta)
            activo = False

        else:
            print("Opcion no valida. Elija un numero del 1 al 4.")

   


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