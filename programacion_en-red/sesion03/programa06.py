while True:
    comando = input("> ")
    parametros = comando.split(" ")
    if comando.startswith("cat"):
        print(f"Ejecutando el comando {parametros[0]} con parametros {parametros [1]}" )
    elif comando.startswith("ls"):
        print(f"El parametro de ls es: {parametros [1]}")
    elif comando.startswith("pwd"):
        print(f"El parametro de pwd es: {parametros [1]}")
    elif comando.startswith("sort"):
        print(f"El parametro de sort es: {parametros [1]}")
    elif comando.startswith("echo"):
        print(f"El parametro de echo es: {parametros [1]}")
    else: 
        print("comando no reconocido")
        break
    #cat, ls, pwd, sort, echo, exit
