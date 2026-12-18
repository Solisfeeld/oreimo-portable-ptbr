#!/usr/bin/env python3
"""MANIFESTO 22/11_e = 22/11_d com UMA correção administrativa (autorizada pelo Mike, 22/11): linha do D2 'et_bg.gim.gz'
(linha 520 do arquivo), campo `aprovacao_visual` — o texto era a cópia do D1 (desde o manifesto de 18/11). Nada mais muda:
imagem, candidato, caminho, hashes, destino, observação e ESTADO (continua pendente: 'CANDIDATA … aguarda').
"""
import csv, hashlib, io
from pathlib import Path

B = Path("/home/mike/Documentos/Oreimo/traducao/IMAGENS_FINAIS_AUDITORIA_17NOV")
ENT = B / "MANIFESTO_IMAGENS_FINAIS_22NOV_d.tsv"; SAI = B / "MANIFESTO_IMAGENS_FINAIS_22NOV_e.tsv"
NOVO = ("CANDIDATA — D2: versão de 17/11 (gerada pelo construtor oficial do D2, pt_ui D2), ANTERIOR ao padrão de lettering dos Extras "
        "aprovado em 20/11; SEM aprovação visual. Decisão do Mike (22/11): seguir o padrão aprovado (fonte de pixel + '_' como o et_bg2), "
        "preservando o fundo e sem aproveitar o lettering do EN — refação só com autorização específica — aguarda")


def main():
    assert hashlib.sha256(ENT.read_bytes()).hexdigest().startswith("88fc7146")
    rows = list(csv.DictReader(io.StringIO(ENT.read_text(encoding="utf-8")), delimiter="\t")); campos = list(rows[0])
    alvo = [i for i, r in enumerate(rows) if r["disco"] == "2" and r["recurso"] == "et_bg.gim.gz"]
    assert len(alvo) == 1 and alvo[0] + 2 == 520, alvo
    r = rows[alvo[0]]; antes = dict(r)
    assert r["aprovacao_visual"].startswith("CANDIDATA — D1 (20/11") and r["md5"] == "0b781525a48ac5238ed490df300c92a6"
    r["aprovacao_visual"] = NOVO
    assert [k for k in r if r[k] != antes[k]] == ["aprovacao_visual"]
    o = io.StringIO(); w = csv.DictWriter(o, fieldnames=campos, delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(rows)
    assert not SAI.exists()
    SAI.write_text(o.getvalue(), encoding="utf-8"); SAI.chmod(0o444)
    a = ENT.read_text(encoding="utf-8").split("\n"); b = SAI.read_text(encoding="utf-8").split("\n")
    print("linhas diferentes:", [i + 1 for i, (x, y) in enumerate(zip(a, b)) if x != y], "| total", len(b) - 1, "|", hashlib.sha256(SAI.read_bytes()).hexdigest())
    print("ANTES:", antes["aprovacao_visual"]); print("DEPOIS:", NOVO)


if __name__ == "__main__":
    main()
