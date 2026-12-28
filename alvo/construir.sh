#!/bin/bash
# Baixa a imagem do Python e o Flask e monta as duas versões do site. Precisa de internet.
set -eu
cd "$(dirname "$0")"
for versao in vulneravel corrigida; do
  docker build --build-arg VERSAO=$versao -t clinica:$versao .
done
echo "PRONTO: as duas versões foram montadas."
