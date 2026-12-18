#!/usr/bin/env python3
"""MANIFESTO 22/11_d = 22/11_c + PIC1 APROVADO (Mike, 22/11) nos 3 destinos de cada disco (JP idênticos byte a byte, 480×272):
  ISO:PSP_GAME/PIC1.PNG · ISO:PSP_GAME/INSDIR/PIC1.PNG (linhas existentes → arquivo final, estado APROVADO) · first.dat:save/PIC1.PNG (nova).
O 22/11_c e os anteriores ficam intactos (somente leitura).
"""
import csv, hashlib, io
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo"); B = ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
ENT = B / "MANIFESTO_IMAGENS_FINAIS_22NOV_c.tsv"; SAI = B / "MANIFESTO_IMAGENS_FINAIS_22NOV_d.tsv"
FIN = "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/_PIC1_FINAIS_22nov"
APR = "APROVADO (Mike, 22/11) — PIC1 completo: créditos 'Tradução brasileira de fã / por Solisfeeld' (inalterados) + círculo 'Disco {n}' (variante 1)"


def main():
    assert hashlib.sha256(ENT.read_bytes()).hexdigest().startswith("808b874c")
    rows = list(csv.DictReader(io.StringIO(ENT.read_text(encoding="utf-8")), delimiter="\t")); campos = list(rows[0]); novos = []
    for d in "12":
        rel = f"{FIN}/D{d}_PIC1_FINAL_APROVADO_22nov.png"; b = (ROOT / rel).read_bytes()
        md5, sha = hashlib.md5(b).hexdigest(), hashlib.sha256(b).hexdigest()
        for rec in ("ISO:PSP_GAME/PIC1.PNG", "ISO:PSP_GAME/INSDIR/PIC1.PNG"):
            r = next(x for x in rows if x["disco"] == d and x["recurso"] == rec)
            r.update(candidata_escolhida=rel, caminho_completo=str(ROOT / rel), md5=md5, sha256=sha, aprovacao_visual=APR.format(n=d))
            r["observacao"] += " · 22/11 (manifesto d): PIC1 completo APROVADO; os 3 destinos (raiz, INSDIR, first.dat save/PIC1) recebem o mesmo arquivo"
        base = next(x for x in rows if x["disco"] == d and x["recurso"] == "ISO:PSP_GAME/PIC1.PNG")
        novos.append({**base, "recurso": "first.dat:save/PIC1.PNG", "original_jp": "first.dat save/PIC1.PNG (= PIC1 da ISO byte a byte)",
                      "destino_integracao": "/PSP_GAME/USRDIR/first.dat › save/PIC1.PNG (PNG inteiro; A3 first_png)",
                      "observacao": "3º destino do PIC1 (fundo dos dados salvos); mesmo arquivo das linhas ISO:PSP_GAME/PIC1.PNG e INSDIR/PIC1.PNG"})
    rows += novos
    o = io.StringIO(); w = csv.DictWriter(o, fieldnames=campos, delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(rows)
    assert not SAI.exists(), "o manifesto d já existe (não sobrescrever)"
    SAI.write_text(o.getvalue(), encoding="utf-8"); SAI.chmod(0o444)
    print(SAI, len(rows), "linhas (+2 novas; 4 atualizadas);", hashlib.sha256(SAI.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
