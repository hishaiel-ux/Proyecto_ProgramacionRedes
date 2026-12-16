import csv
with open ("base_datos.csv", "r", encoding="UTF-8", newline="") as archivo:
    bd= csv.reader (archivo)
    #print (bd)
    for datos in bd :
        print (datos)

fila = ["5","Switch", "S002"]


with open ("base_datos.csv", "a", encoding="UTF-8", newline="\n") as archivo:
    csv.writer(archivo).writerow(fila)