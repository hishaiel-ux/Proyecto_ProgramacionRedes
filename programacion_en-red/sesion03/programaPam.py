#suma 1 2
#resta 8 2
print("OPERACIONES")
print("suma, resta,multiplicacion, division")
print("salir")
operacion = input("operación> ").lower
# operacion = operacion.lower
cadena = operacion.split(" ")
tamaño = len(cadena)



def suma(cadena):
    suma = 0
    for numero in cadena[1:tamaño]:
        conver= int(numero)
        suma = suma + conver
    return suma

def resta (cadena) :
    resta = int(cadena[1])
    for numero in cadena[2:tamaño] :
        conver= int(numero)
        resta = resta - conver
    return resta

def mul (cadena):
    mul = int(cadena[1])
    for numero in cadena[2:tamaño] :
        conver= int(numero)
        mul = mul * conver
    return mul

def div (cadena):
    div = int(cadena[1])
    for numero in cadena[2:tamaño] :
        conver= int(numero)
        if conver == 0 :
            print("no se puede dividir entre 0")
            return 1
        else :
            div= div/conver
    return div

while cadena[0] != "salir" :

    if cadena[0] == "suma" :
        print(suma(cadena))
       

    elif cadena[0] == "resta" :
       print(resta(cadena))

    elif cadena[0] == "multiplicacion" :
        
        print(mul(cadena))

    elif cadena[0] == "division" :
        if div(cadena) == 1:
            break
        else: 
            print(div(cadena))

    elif cadena[0] == "salir" :
        print("saliendo...")
        break
    else :
        print("operación inválida")

    operacion = input("operación> ")
    cadena = operacion.split(" ")
    tamaño = len(cadena)

