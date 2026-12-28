#!/bin/bash
# Liga as duas versões, só nesta máquina (127.0.0.1). Não precisa de internet.
set -eu
cd "$(dirname "$0")"
ligar() {
  docker rm -f "clinica-$1" >/dev/null 2>&1 || true
  docker run -d --name "clinica-$1" -p "127.0.0.1:$2:5000" --env-file clinica.env \
    -e "NOME_COOKIE=clinica_$1" --read-only --tmpfs /tmp --cap-drop ALL \
    --security-opt no-new-privileges "clinica:$1" >/dev/null
}
ligar vulneravel 5000
ligar corrigida 5001
sleep 3
docker ps
