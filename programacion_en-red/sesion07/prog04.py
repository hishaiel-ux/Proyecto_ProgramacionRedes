import os

while True:
    comando = input("> ")
    parametros = comando.split(" ")

    if comando.startswith("ls"):
        if parametros[1] == "":
            l5= os.listdir()
            for arch in ls : 
                print(arch)
        elif parametros[1] == "-la":
            ls= os.listdir()
            for arch in ls :
                print (arch)        
            
    elif comando.startswith("pwd"):
        pwd= os.getcwd() 
        print(pwd)

    elif comando.startswith("cd"):
        cd = os.chdir(parametros[1])
        print(f"Se ha cambiado el directorio a {parametros[1]}")

    elif comando.startswith("echo"):
        echo= os.getenv(parametros[1]) 
        print(echo)

    elif comando.startswith("exit"):
        break

    else: 
        print("comando no reconocido")
        
