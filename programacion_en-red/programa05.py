texto = "Esto lo vamos a cifrar"
k = 2

print("texto normal: ", texto)
print("texto cifrado: ", end="")

for c in texto:
    c_valor = ord(c)
    # print(f"El valor de {c} es {c_valor}")
    cc = chr(c_valor + k)
    print(cc,end="")
