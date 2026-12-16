import platform
import psutil
import time
import cpuinfo

print (platform.system())
print (platform.architecture())
print (platform.processor())
print (platform.uname())

uso_total = psutil.cpu_percent(interval=1)
nucleos_fisicos = psutil.cpu_count(logical=False) 
nucleos_logicos = psutil.cpu_count(logical=True)
freq_cpu = psutil.cpu_freq() 
memoria_instalada = psutil.virtual_memory
disco = psutil.disk_usage("/")
disco_home = psutil.disk_usage("/home")

print (f"% de usdo de cpu: {uso_total}")
print (f"% Procesadores fisicos {nucleos_fisicos}")
print (f"% Procesadores logicos {nucleos_logicos}")
print (f"% Frecuencia del procesador {freq_cpu}")
print(f"Memoria del sistema {memoria_instalada}")
print(f"Capacidad de disco {disco}")

inicio = psutil.net_io_counters()
time.sleep(5)
fin = psutil.net_io_counters()
enviados = fin.bytes_sent - inicio.bytes_sent
recibidos = fin.bytes_recv - inicio.bytes_recv
print (f"Bytes enviados {enviados}, bytes recibidos {recibidos}")

info = cpuinfo.get_cpu_info()
print(info)

