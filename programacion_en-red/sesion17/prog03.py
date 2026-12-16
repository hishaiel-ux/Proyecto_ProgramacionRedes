import time
import random
import threading

# Lock evita que dos hilos mezclen sus textos en la misma línea al imprimir
lock = threading.Lock()

def racer(nombre, caracter):
    racerx = caracter
    for x in range(21):
        tiempo_carrera = random.uniform(0.1, 0.5)
        with lock:
            print(f"{nombre}: {racerx}")
        time.sleep(tiempo_carrera)
        racerx += caracter
    with lock:
        print(f"¡{nombre} ha llegado a la meta!")

hilos = []
nombres = ["R1", "R2", "R3", "R4", "R5"]
caracteres = ["*", "+", "#", "-", "="]

# Creamos e iniciamos un hilo por cada corredor
for i in range(len(nombres)):
    hilo = threading.Thread(target=racer, args=(nombres[i], caracteres[i]))
    hilos.append(hilo)
    hilo.start()

# Esperamos a que todos los hilos terminen antes de cerrar el programa
for hilo in hilos:
    hilo.join()

print("Carrera finalizada.")