mail = "mailto://juan@uv.mx subject:Examen el miercoles"
#Usuario es juan
#Dominio es uv.mx
#Asunto Examen es el miercoles

cseparada= mail.replace("//", "//  ")
cseparada= cseparada.replace("@", "  @  ")
cseparada= cseparada.replace("subject:", " subject:  ")
parametros = cseparada.split ("  ")

usuario= parametros[1]
dominio= parametros[3]
asunto= parametros[5]

print(f"El usuario es: {usuario}")
print(f"El dominio es: {dominio}")
print(f"El asunto es: {asunto}")

