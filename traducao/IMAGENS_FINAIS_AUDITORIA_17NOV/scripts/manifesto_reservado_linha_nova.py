#!/usr/bin/env python3
"""Nova revisão do manifesto (01/12) com UMA linha nova no fim para um balão reservado do D2 aprovado pelo Mike; demais linhas byte a byte.
Confere sha256 do anterior, ausência do recurso, proteção 0444 do PNG; destino_integracao copiado da linha-modelo (CKUR_0016TC).
O texto de aprovação nunca contém as palavras que a A3 lê como pendência.
Uso: python3 manifesto_reservado_linha_nova.py ANTERIOR SHA_ANT NOVA NOME PNG_REL "texto da aprovação" "ppsspp" "observação" """
import hashlib, re, sys
from pathlib import Path

IF = Path(__file__).resolve().parents[1]; ROOT = IF.parents[1]
ant, sha_ant, nova, nome, rel, txt, pps, obs = sys.argv[1:9]
assert not re.search(r"CANDIDATA|aguarda|conferir|pendente|derivado", txt), txt
A = IF / f"MANIFESTO_IMAGENS_FINAIS_{ant}.tsv"; N = IF / f"MANIFESTO_IMAGENS_FINAIS_{nova}.tsv"
assert hashlib.sha256(A.read_bytes()).hexdigest() == sha_ant and not N.exists()
linhas = A.read_text(encoding="utf-8").rstrip("\n").split("\n")
assert not any(l.split("\t")[1:2] == [f"{nome}.gim"] for l in linhas)
modelo = next(l.split("\t") for l in linhas if l.split("\t")[:2] == ["2", "CKUR_0016TC.gim"])
p = ROOT / rel; b = p.read_bytes(); assert p.stat().st_mode & 0o222 == 0
nova_l = ["2", f"{nome}.gim", "E. balões de réplica", f"image_tukkomi/{nome}.gim", rel, str(p), hashlib.md5(b).hexdigest(), hashlib.sha256(b).hexdigest(),
          f"APROVADO DEFINITIVO (Mike, 01/12): {txt}", pps, modelo[10].replace("CKUR_0016TC", nome), f"{nova}: {obs}; linha nova"]
N.write_text("\n".join(linhas) + "\n" + "\t".join(nova_l), encoding="utf-8"); N.chmod(0o444)
print(N, "sha256", hashlib.sha256(N.read_bytes()).hexdigest())
