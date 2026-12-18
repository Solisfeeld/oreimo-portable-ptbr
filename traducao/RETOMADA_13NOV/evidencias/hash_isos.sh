#!/bin/bash
# Hash (md5 + sha256) de todas as ISOs do projeto, só leitura.
cd /home/mike/Documentos/Oreimo
find . -name '*.iso' -not -path './oreimo-es-main/*' -print0 | sort -z | while IFS= read -r -d '' f; do
  s=$(stat -c %s "$f"); m=$(md5sum "$f" | cut -d' ' -f1); h=$(sha256sum "$f" | cut -d' ' -f1)
  printf '%s\t%s\t%s\t%s\n' "$f" "$s" "$m" "$h"
done
