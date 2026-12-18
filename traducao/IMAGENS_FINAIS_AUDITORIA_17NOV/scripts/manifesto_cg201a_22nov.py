#!/usr/bin/env python3
"""MANIFESTO 22/11 (b) = MANIFESTO_IMAGENS_FINAIS_22NOV.tsv (intacto, somente leitura) + 1 linha: D1 CG201A.gim APROVADA (Mike, 22/11).
A chave "CG201A.gim" cobre os 8 destinos (image_event/CG201A.gim + 7 cópias script/<cena>/002image_event/CG201A.gim). Nada integrado.
"""
import csv, hashlib
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent
M22 = OUT / "MANIFESTO_IMAGENS_FINAIS_22NOV.tsv"; M22B = OUT / "MANIFESTO_IMAGENS_FINAIS_22NOV_b.tsv"
APR = OUT / "candidatas/_CG201A_D1/CG201A_D1_pt_APROVADA_22nov.png"
assert hashlib.sha256(M22.read_bytes()).hexdigest() == "40889531d6b8e9d5e9e91e981a1b20f1fbb9add9a6d8fd51d55cacc6c5a5b9e0"
assert not M22B.exists()
L = list(csv.DictReader(open(M22, encoding="utf-8"), delimiter="\t")); campos = list(L[0]); b = APR.read_bytes()
DEST = ["image_event/CG201A.gim"] + [f"script/{c}/002image_event/CG201A.gim" for c in ("GIFG_0000A", "HKYM_0000E", "IYAN_0000E", "JROC_0000E", "KIFK_0000A", "LAKA_0000", "MGIM_0000")]
L.append({**{k: "" for k in campos}, "disco": "1", "recurso": "CG201A.gim", "grupo": "S. CGs de perspectiva (CG201A do D1)", "original_jp": "image_event/CG201A.gim",
          "candidata_escolhida": str(APR.relative_to(OUT.parent.parent)), "caminho_completo": str(APR), "md5": hashlib.md5(b).hexdigest(), "sha256": hashlib.sha256(b).hexdigest(),
          "aprovacao_visual": "APROVADA DEFINITIVA (Mike, 22/11): 'Mudança de Perspectiva' / 'História Alternativa' (tipografia da CG302A V1; fundo, K e paleta do D1)",
          "ppsspp": "não testado no jogo (só textura); ciclo GIM 0 px", "destino_integracao": " ; ".join(DEST),
          "observacao": "exibida pelo bloco 212 no início de 7 cenas de abertura de rota; 512×272, alfa = JP, paleta = JP, GIM formato 5"})
with open(M22B, "w", encoding="utf-8", newline="") as fo:
    w = csv.DictWriter(fo, fieldnames=campos, delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(L)
M22B.chmod(0o444); print(len(L), "linhas · sha256", hashlib.sha256(M22B.read_bytes()).hexdigest())
