import threading
import time

def alerta (numero):
    print("revisando estatus")
    time.sleep(3)

ha1=threading.Thread(target=alerta, args=(1,))
ha1.start()

ha2=threading.Thread(tarjet=alerta, args=(2,))
ha2.start()

alerta(1)
alerta(2)