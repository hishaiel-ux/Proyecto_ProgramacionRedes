#!/usr/bin/env bash
# Crea 3 máquinas virtuales Debian 13 ligeras en VirtualBox, cada una con un
# servicio y el agente del monitor de red instalado como servicio de systemd.
#
#   cliente01  192.168.56.11  apache2  (80/TCP)
#   cliente02  192.168.56.12  vsftpd   (21/TCP)
#   cliente03  192.168.56.13  mariadb  (3306/TCP)
#
# El servidor central corre en el equipo anfitrión (192.168.56.1, vboxnet0).
# Uso: bash vms/crear_vms.sh
set -euo pipefail

PROYECTO="$(cd "$(dirname "$0")/.." && pwd)"
DIR_VMS="$HOME/VirtualBox VMs/monitor_red"
IMAGEN="$DIR_VMS/debian-13-generic-amd64.qcow2"
BASE_VDI="$DIR_VMS/debian13-base.vdi"
RED_HOSTONLY="vboxnet0"
SERVIDOR="192.168.56.1"
MEMORIA=512
LLAVE_PUB="$(cat "$HOME/.ssh/id_ed25519.pub")"
# Contrasena del usuario "redes" en las VMs. Definela antes de ejecutar:
#   CLAVE_REDES='tu_clave' bash vms/crear_vms.sh
# El acceso normal es por llave SSH; esta clave solo sirve para la consola.
CLAVE_REDES="${CLAVE_REDES:-CAMBIAR_ESTA_CLAVE}"

# nombre  ip              mac_lab        mac_nat        paquetes                       intervalo
VMS=(
  "cliente01 192.168.56.11 080027560011 080027000011 apache2 10"
  "cliente02 192.168.56.12 080027560012 080027000012 vsftpd 10"
  "cliente03 192.168.56.13 080027560013 080027000013 mariadb-server 10"
)

mac_con_puntos() { echo "$1" | sed 's/../&:/g; s/:$//'; }
b64() { base64 -w0 "$1"; }

if [ ! -f "$BASE_VDI" ]; then
  echo ">> Convirtiendo la imagen qcow2 a VDI"
  qemu-img convert -O vdi "$IMAGEN" "$BASE_VDI"
fi

for definicion in "${VMS[@]}"; do
  read -r NOMBRE IP MAC_LAB MAC_NAT PAQUETE INTERVALO <<<"$definicion"
  VM="monitor-$NOMBRE"
  if VBoxManage showvminfo "$VM" >/dev/null 2>&1; then
    echo ">> $VM ya existe; se omite"
    continue
  fi
  echo ">> Creando $VM ($IP, $PAQUETE)"
  DIR="$DIR_VMS/$VM"
  mkdir -p "$DIR/seed"

  # ---------- cloud-init: red ----------
  cat >"$DIR/seed/network-config" <<EOF
version: 2
ethernets:
  nat:
    match: {macaddress: "$(mac_con_puntos $MAC_NAT | tr 'A-F' 'a-f')"}
    dhcp4: true
  lab:
    match: {macaddress: "$(mac_con_puntos $MAC_LAB | tr 'A-F' 'a-f')"}
    dhcp4: false
    addresses: [$IP/24]
EOF

  cat >"$DIR/seed/meta-data" <<EOF
instance-id: $VM-1
local-hostname: $NOMBRE
EOF

  # Configuración adicional según el servicio
  EXTRA=""
  if [ "$PAQUETE" = "mariadb-server" ]; then
    EXTRA='  - path: /etc/mysql/mariadb.conf.d/99-red.cnf
    content: |
      [mysqld]
      bind-address = 0.0.0.0'
  fi
  if [ "$PAQUETE" = "apache2" ]; then
    EXTRA='  - path: /var/www/html/index.html
    content: |
      <h1>'"$NOMBRE"' · Apache · Proyecto Integrador Programación en Red</h1>'
  fi

  # ---------- cloud-init: usuario, paquetes y agente ----------
  cat >"$DIR/seed/user-data" <<EOF
#cloud-config
hostname: $NOMBRE
manage_etc_hosts: true
timezone: America/Mexico_City
users:
  - name: redes
    groups: [sudo]
    sudo: "ALL=(ALL) NOPASSWD:ALL"
    shell: /bin/bash
    lock_passwd: false
    ssh_authorized_keys:
      - $LLAVE_PUB
chpasswd:
  expire: false
  users:
    - {name: redes, password: $CLAVE_REDES, type: text}
ssh_pwauth: true
package_update: true
packages:
  - python3-psutil
  - $PAQUETE
write_files:
  - path: /opt/monitor_red/agente.py
    encoding: b64
    content: $(b64 "$PROYECTO/monitor_red/agente.py")
  - path: /etc/systemd/system/agente-monitor.service
    content: |
      [Unit]
      Description=Agente del monitor de red (Proyecto Integrador)
      After=network-online.target
      Wants=network-online.target

      [Service]
      WorkingDirectory=/opt/monitor_red
      ExecStart=/usr/bin/python3 -u /opt/monitor_red/agente.py
      Restart=always
      RestartSec=5

      [Install]
      WantedBy=multi-user.target
$EXTRA
runcmd:
  - systemctl daemon-reload
  - systemctl restart mariadb || true
  - systemctl enable --now agente-monitor.service
  - echo "MONITOR_RED_LISTO" > /dev/ttyS0
EOF

  genisoimage -quiet -output "$DIR/seed.iso" -volid cidata -joliet -rock \
    "$DIR/seed/user-data" "$DIR/seed/meta-data" "$DIR/seed/network-config"

  # ---------- máquina virtual ----------
  VBoxManage createvm --name "$VM" --ostype Debian_64 --basefolder "$DIR_VMS" --register >/dev/null
  VBoxManage modifyvm "$VM" --memory "$MEMORIA" --cpus 1 --vram 16 \
    --graphicscontroller vmsvga --audio-enabled off --usb-ohci off --boot1 disk --boot2 none \
    --nic1 nat --nictype1 virtio --macaddress1 "$MAC_NAT" \
    --nic2 hostonly --hostonlyadapter2 "$RED_HOSTONLY" --nictype2 virtio --macaddress2 "$MAC_LAB" \
    --uart1 0x3F8 4 --uart-mode1 file "$DIR/consola.log"
  VBoxManage clonemedium disk "$BASE_VDI" "$DIR/$VM.vdi" >/dev/null
  VBoxManage storagectl "$VM" --name SATA --add sata --controller IntelAhci --portcount 2
  VBoxManage storageattach "$VM" --storagectl SATA --port 0 --device 0 --type hdd --medium "$DIR/$VM.vdi"
  VBoxManage storageattach "$VM" --storagectl SATA --port 1 --device 0 --type dvddrive --medium "$DIR/seed.iso"
  VBoxManage startvm "$VM" --type headless
done

echo
echo "Listo. El primer arranque instala paquetes (2-5 min). Progreso:"
echo "  tail -f \"$DIR_VMS\"/monitor-cliente0*/consola.log"
echo "Acceso: ssh redes@192.168.56.11  (llave SSH, o contraseña \$CLAVE_REDES)"
