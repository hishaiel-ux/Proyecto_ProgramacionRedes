import threading
import time    # sleep
import random

def racer(nombre, caracter):
    racerx = caracter
    for x in range(1, 21) :
        print(racerx)
        t = random.uniform(0.1,1)
        time.sleep(t) # De 0.1 a 
        racerx = racerx + caracter
    print(f"Gané !!! {nombre}")
    

hilos = []
nombres = ["R1", "R2", "R3", "R4", "R5"]
caracteres = ["😀","😆","😅","🙂","🙃"]
for i in range(0,5) :
    hilo = threading.Thread( target=racer, args=(nombres[i],caracteres[i]) )
    hilos.append(hilo)
    hilo.start()

### Unimos nuevamente la ejecución de todos los hilos

for h in hilos :
    h.join()
    
print("Fin de la carrera ...")




