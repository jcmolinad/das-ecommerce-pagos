#!/usr/bin/env bash
# Cambia el reparto de tráfico entre blue y green sin detener el servicio.
#   ./desplegar.sh blue          todo el tráfico a blue (versión estable)
#   ./desplegar.sh green         Blue-Green: todo el tráfico a green
#   ./desplegar.sh canary 10     Canary: 10 % a green, 90 % a blue
#   ./desplegar.sh rollback      vuelve todo a blue
set -euo pipefail
cd "$(dirname "$0")"

modo="${1:-}"
case "$modo" in
  blue|rollback) blue="server pagos-blue:8000;";         green="server pagos-green:8000 down;"; msg="100 % blue" ;;
  green)         blue="server pagos-blue:8000 down;";    green="server pagos-green:8000;";      msg="100 % green" ;;
  canary)
    pct="${2:-10}"
    if ! [[ "$pct" =~ ^[0-9]+$ ]] || (( pct < 1 || pct > 99 )); then
      echo "El porcentaje debe ser un número entre 1 y 99"; exit 1
    fi
    blue="server pagos-blue:8000 weight=$((100 - pct));"; green="server pagos-green:8000 weight=$pct;"
    msg="canary: $pct % green, $((100 - pct)) % blue" ;;
  *) echo "Uso: $0 blue | green | canary <porcentaje> | rollback"; exit 1 ;;
esac

cat > nginx/default.conf <<CONF
# Archivo generado por desplegar.sh ($msg).
upstream pagos {
    $blue
    $green
}

server {
    listen 80;
    location / {
        proxy_pass http://pagos;
        proxy_next_upstream off;
        add_header X-Servido-Por \$upstream_addr always;
    }
}
CONF

docker compose exec -T balanceador nginx -s reload >/dev/null 2>&1
sleep 2   # nginx termina las conexiones en curso antes de aplicar el cambio
echo "Tráfico actualizado: $msg"
