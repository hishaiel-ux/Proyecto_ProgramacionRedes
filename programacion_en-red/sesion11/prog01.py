import socket  

HOST = "0.0.0.0"  
PUERTO = 5000  


def suma(cadena):  
    tamaño = len(cadena)  
    resultado = 0  
    for numero in cadena[1:tamaño]:  
        conver = int(numero)  
        resultado = resultado + conver  
    return resultado  


def resta(cadena):  
    tamaño = len(cadena)  
    resultado = int(cadena[1])  
    for numero in cadena[2:tamaño]:  
        conver = int(numero)  
        resultado = resultado - conver  
    return resultado  


def mul(cadena):  
    tamaño = len(cadena)  
    resultado = int(cadena[1])  
    for numero in cadena[2:tamaño]:  #[cite: 5]
        conver = int(numero)  #[cite: 5]
        resultado = resultado * conver  #[cite: 5]
    return resultado  #[cite: 5]


def div(cadena):  #[cite: 5]
    tamaño = len(cadena)  #[cite: 5]
    resultado = int(cadena[1])  #[cite: 5]
    for numero in cadena[2:tamaño]:  #[cite: 5]
        conver = int(numero)  #[cite: 5]
        if conver == 0:  #[cite: 5]
            return "Error: no se puede dividir entre 0"  #[cite: 5]
        else:
            resultado = resultado / conver  #[cite: 5]
    return resultado  #[cite: 5]


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:  #[cite: 4]
    servidor.setsockopt(
        socket.SOL_SOCKET, socket.SO_REUSEADDR, 1
    )  #[cite: 4]
    servidor.bind((HOST, PUERTO))  #[cite: 4]
    servidor.listen(1)  #[cite: 4]
    print(f"Servidor escuchando en {HOST}:{PUERTO}")  #[cite: 4]

    conexion, direccion = servidor.accept()  #[cite: 4]
    with conexion:  #[cite: 4]
        print("Conexión recibida desde:", direccion)  #[cite: 4]
        while True:
            datos = conexion.recv(1024)  #[cite: 4]
            if not datos:
                break

            mensaje = datos.decode("utf-8")  #
            cadena = mensaje.split(" ")  #[cite: 5]

            if cadena[0] == "salir":  #[cite: 5]
                conexion.sendall(
                    b"Saliendo..."
                )  #
                break

            if cadena[0] == "suma":  #[cite: 5]
                respuesta = str(suma(cadena))
            elif cadena[0] == "resta":  #[cite: 5]
                respuesta = str(resta(cadena))
            elif cadena[0] == "multiplicacion":  #[cite: 5]
                respuesta = str(mul(cadena))
            elif cadena[0] == "division":  #[cite: 5]
                respuesta = str(div(cadena))
            else:
                respuesta = "Operacion invalida"  #[cite: 5]

            conexion.sendall(respuesta.encode("utf-8"))  #[cite: 1, 2, 4]