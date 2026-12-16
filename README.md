# Administración de redes en sistemas centralizados

Proyecto Integrador · Programación en Red · NRC 19141 · Universidad Veracruzana

Prototipo cliente-servidor de inventario y monitoreo. Cada máquina Debian ejecuta un
**agente** que cada 10 segundos reporta por TCP (JSON terminado en salto de línea) su nombre,
sistema operativo y servicios abiertos. El **servidor central** valida que la IP esté en el
rango autorizado, vigila la disponibilidad de los equipos y publica el inventario en una API REST.
El **panel del administrador** (`tabla.py`, ttkbootstrap) es un programa aparte que consulta esa
API por HTTP cada 2 segundos y muestra los equipos en una tabla.

## Red

| Equipo | IP | Servicio |
|---|---|---|
| Servidor (equipo anfitrión, `vboxnet0`) | 192.168.56.1 | agentes 9000/TCP · API 5000/TCP |
| cliente01 | 192.168.56.11 | Apache (80) |
| cliente02 | 192.168.56.12 | vsftpd (21) |
| cliente03 | 192.168.56.13 | MariaDB (3306) |

Rango autorizado para agentes: **192.168.56.11 – 192.168.56.30**.

## Requisitos y arranque

Python 3 con `psutil`, `flask`, `requests` y `ttkbootstrap` (instalados en `.venv`).
En las VMs solo se necesita `python3-psutil`.

```bash
bash vms/crear_vms.sh          # solo la primera vez: crea las 3 VMs (el agente arranca solo)
cd monitor_red
../.venv/bin/python servidor.py   # terminal 1: recibe a los agentes y atiende la API
../.venv/bin/python tabla.py      # terminal 2: panel del administrador (consulta la API)
../.venv/bin/python pruebas.py    # terminal 3: pruebas de concurrencia y errores
```

Consulta REST: `http://192.168.56.1:5000/api/maquinas`, `/api/maquinas/cliente01`, `/api/eventos`.

## Estados

| Estado | Cuándo |
|---|---|
| ACTIVO | El agente reporta a tiempo. |
| DESCONECTADO | 3 intervalos sin reporte, pero la máquina **responde** a ping o a un puerto TCP. Su IP queda en **espera 30 s**: el primer intento recibe un aviso (`ESPERA`, E06) y los siguientes se cierran sin respuesta. |
| CAIDO | 3 intervalos sin reporte y la máquina **no responde** ni a ping ni a TCP. |

Demostración:

```bash
ssh redes@192.168.56.12 sudo systemctl stop agente-monitor    # -> DESCONECTADO
ssh redes@192.168.56.12 sudo systemctl start agente-monitor   # -> ESPERA, rechazos, RECUPERADO
VBoxManage controlvm monitor-cliente03 poweroff               # -> CAIDO
VBoxManage startvm monitor-cliente03 --type headless          # -> RECUPERADO
```

## Archivos

| Archivo | Contenido | Responsable |
|---|---|---|
| `servidor.py` | `recibir_linea`, `ip_valida`, `registrar_reporte`, `atender_agente` | Horus Shaiel Hernández Iriarte |
| `datos.py`, `tabla.py` | Datos compartidos con candado y bitácora; panel ttk que consume la API REST | Horus Shaiel Hernández Iriarte |
| `agente.py` | `recolectar_datos`, `detectar_servicios`, `enviar_reporte` | Katia Itzel Suárez Andrade |
| `monitor.py`, `api.py` | `hacer_ping`, `puerto_abierto`, `revisar_equipo`, `vigilar`, API REST | Alexander Palmeros Rodríguez |
| `pruebas.py` | Pruebas de la sección 7 | Equipo |
| `vms/crear_vms.sh` | Crea las 3 VMs Debian con cloud-init | Equipo |
