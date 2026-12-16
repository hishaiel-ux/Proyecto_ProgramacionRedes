## Uso de cadenas
http = "https://www-uv.mx"

long_http = len(http)

print(f"La url {http} es de longitud {long_http}")

clave = input("dame una clave mayor de 8 caracteres:")
long_clave = len(clave)

if long_clave > 8 :
    print("clave aceptada")
else:
    print("clave no aceptada")

    