#!/usr/bin/env bash
# Envía N solicitudes al balanceador y cuenta qué versión respondió cada una.
#   ./observar.sh        100 solicitudes
#   ./observar.sh 50     50 solicitudes
n="${1:-100}"
for _ in $(seq "$n"); do
  curl -s -w ' %{http_code}\n' http://localhost:8080/salud \
    | sed -E 's/.*"color":"([a-z]+)".* ([0-9]+)$/\1 (HTTP \2)/'
done | sort | uniq -c
