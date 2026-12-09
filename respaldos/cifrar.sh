#!/usr/bin/env bash
set -euo pipefail
umask 077

if [[ $# -ne 1 || ! -f "$1" ]]; then
  printf 'Uso: %s ARCHIVO_LOCAL\n' "$0" >&2
  exit 2
fi

backup_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
recipient_file="$backup_dir/destinatarios.txt"
if [[ ! -s "$recipient_file" ]]; then
  printf 'Falta un destinatario público en %s\n' "$recipient_file" >&2
  exit 2
fi

if ! command -v age >/dev/null; then
  printf 'Instala age para cifrar el respaldo.\n' >&2
  exit 2
fi

temporary_file=$(mktemp -- "$backup_dir/.cifrado.XXXXXXXX")
trap 'rm -f -- "$temporary_file"' EXIT

age --encrypt --recipients-file "$recipient_file" < "$1" > "$temporary_file"
if [[ $(wc -c < "$temporary_file") -gt 99614720 ]]; then
  printf 'El respaldo excede 95 MiB. Separa la exportación en archivos más pequeños.\n' >&2
  exit 1
fi

suffix=${temporary_file##*.}
backup_file="$backup_dir/respaldo-$(date -u +%Y%m%dT%H%M%SZ)-$suffix.age"
ln -- "$temporary_file" "$backup_file"
printf '%s\n' "$backup_file"
