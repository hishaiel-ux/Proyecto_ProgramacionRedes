opcion=int (input ("Selecciona una opcion \n 1: Solo 2 parametros \n 2: Mas de 2 parametros "))

while opcion == 1:
    comando = (input("Ingresa la indicacion y 2 parametros: "))
    parametro = comando.split (" ")
    if parametro[0] == "exit":
        break

    parametro[1] = int (parametro[1])
    parametro[2] = int (parametro[2])

    if parametro[0] == "suma":
        resultado = parametro[1] + parametro [2]
        print (f"{resultado}")
    elif parametro[0] == "resta":
        resultado = parametro[1] - parametro [2]
        print (f"{resultado}")
    elif parametro[0] == "multiplicacion":
        resultado = parametro[1] * parametro [2]
        print (f"{resultado}" )
    elif parametro[0] == "division":
        resultado = parametro[1] / parametro [2]
        print (f"{resultado}")

while opcion == 2:
    comando = (input("Ingresa la indicacion y 2 o mas parametros: "))
    parametro = comando.split (" ")


    for i in parametro:
        if i != parametro[0]:
            i = int (i)

    if parametro[0] == "suma":  
        a=0 
        for i in parametro:
            if i != parametro[0]:
                a = a + int (i) 
        print (a)    

    if parametro[0] == "resta":  
        a 
        for i in parametro:
            if i != parametro[0]:
                a = int (i) - int (i+1) 
        print (a)         


        
            
