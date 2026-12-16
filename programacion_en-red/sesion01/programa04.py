#Programa calculo de latencia
#Pide un comando de manera iterativa, hasta que se ingrese exit
#Los comandos especificados deberan dar las siguientes salidas
#Cat: Esto esta en linux
#Ls: Listando archivos
#pwd: /home/horus-12
#exit: termina el programa
#Autor: Horus
#Fecha 19/06/2024
#Version 1.0


bandera = 1
print("bash>")

while bandera == 1:
    comando = input ("Ejecutando {comando}")
    if comando == "ls": 
        print ("Listando archivos")
    elif comando == "cat":
        print ("Esto esta en linux")
    elif comando == "pwd":
        print ("/home/horus-12")
    elif comando == "exit":
        bandera = 0
    else:
        print ("Comando no identificado")