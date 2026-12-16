comando1 = "ls -la"
comando2 = "cat /etc/passwd"

if comando1.startswith("ls") :
    print("Tengo que ejecutar un ls ")
    parametros = comando1.split(" ")
    print(f"El parametro de ls es {parametros[1]} ")

if comando2.startswith("cat"):
    print("Tengo que ejecutar un cat")
    parametros = comando2.split (" ")
    print(f"El parametro de cat es {parametros[1]}")
    subcarpetas = parametros[1].split ("/")
    print(f"las subcarpetas de cat son {subcarpetas[1]} y {subcarpetas[2]}")

    
