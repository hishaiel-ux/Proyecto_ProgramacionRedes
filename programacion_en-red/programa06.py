ip = "192.168.100.5"
bandera=0
for i in ip:
    if i != ".":
        print(i, end="")    

    else: 
        bandera += 1
        print(f" {bandera}")
