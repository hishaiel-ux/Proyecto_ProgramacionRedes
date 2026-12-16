# Cómo sube cada integrante su parte al repositorio

Cada integrante sube **desde su propia cuenta de GitHub** los archivos de sus funciones.
Antes de hacer commit, léanlos, pruébenlos y ajusten lo que quieran: el profesor puede
preguntarles cómo funciona cada función.

| Integrante | Archivos | Funciones |
|---|---|---|
| Katia Itzel Suárez Andrade | `monitor_red/agente.py` | `recolectar_datos`, `detectar_servicios`, `enviar_reporte` |
| Alexander Palmeros Rodríguez | `monitor_red/monitor.py`, `monitor_red/api.py` | `hacer_ping`, `puerto_abierto`, `revisar_equipo`, `vigilar`, endpoints REST |

## 1. Horus (una sola vez)

```bash
git config user.name "Horus Shaiel Hernández Iriarte"
git config user.email "<correo de tu cuenta de GitHub>"
git branch -m main
git add .gitignore README.md CONTRIBUIR.md diagramas vms \
        monitor_red/datos.py monitor_red/servidor.py monitor_red/tabla.py monitor_red/pruebas.py
git commit -m "Servidor central: recepción concurrente, validación y panel que consume la API"
```

Crea el repositorio vacío en GitHub (sin README) y:

```bash
git remote add origin https://github.com/<usuario>/<repositorio>.git
git push -u origin main
```

En GitHub: **Settings → Collaborators → Add people** e invita a Katia y a Alexander.
Después mándales sus archivos (`agente.py` a Katia; `monitor.py` y `api.py` a Alexander).

## 2. Katia y Alexander (cada quien en su computadora)

```bash
git clone https://github.com/<usuario>/<repositorio>.git
cd <repositorio>
git config user.name "Nombre Apellido"
git config user.email "<correo de su cuenta de GitHub>"
git switch -c agente                 # Alexander: git switch -c monitoreo
```

Copien su archivo a la carpeta `monitor_red/`, pruébenlo (ver README) y súbanlo:

```bash
# Katia
git add monitor_red/agente.py
git commit -m "Agente: recolección de datos, detección de servicios y envío de reportes"
git push -u origin agente

# Alexander
git add monitor_red/monitor.py
git commit -m "Monitor de disponibilidad: ping, verificación TCP y penalización"
git add monitor_red/api.py
git commit -m "API REST de consulta con Flask"
git push -u origin monitoreo
```

En GitHub aparecerá **Compare & pull request**: ábranlo y Horus lo acepta con **Merge**.
Luego todos actualizan con `git switch main && git pull`.

Es mejor hacer un commit por función. Si alguien mejora su función después, puede hacer
otro commit en su rama.
