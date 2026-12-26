#!/usr/bin/env bash
# BLACK UNLEASHED · OSINT rápido de um domínio (uso autorizado)
# uso: bash osint_rapido.sh dominio.com
set -u
D="${1:-}"
if [ -z "$D" ]; then echo "uso: bash osint_rapido.sh dominio.com"; exit 1; fi
OUT="osint-${D}-$(date +%Y%m%d-%H%M%S)"
mkdir -p "$OUT"
{
  echo "== whois"; whois "$D" 2>&1 | head -40
  echo "== A"; dig +short A "$D" 2>&1
  echo "== MX"; dig +short MX "$D" 2>&1
  echo "== TXT"; dig +short TXT "$D" 2>&1
  echo "== NS"; dig +short NS "$D" 2>&1
} > "$OUT/dns-whois.txt"
command -v subfinder >/dev/null 2>&1 && subfinder -d "$D" -silent > "$OUT/subdominios.txt" 2>/dev/null || echo "subfinder nao instalado" > "$OUT/subdominios.txt"
command -v theHarvester >/dev/null 2>&1 && theHarvester -d "$D" -b all -l 200 -f "$OUT/harvester" >/dev/null 2>&1 || true
command -v gau >/dev/null 2>&1 && gau "$D" 2>/dev/null | head -200 > "$OUT/urls-antigas.txt" || true
echo "Resultado em: $OUT"
ls -la "$OUT"
