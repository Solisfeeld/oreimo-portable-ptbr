#!/usr/bin/env python3
"""Manifesto 22NOV_h (29/11): = 22NOV_g (intacto) + 1 linha nova: D2 image_main/ORN199.gim ('WARNING!' → 'CUIDADO!') por REUSO DIRETO do
recurso aprovado do D1 (image_main/ORN99; GIM entregue md5 3d5c6432…), autorizado pelo Mike em 29/11. JP D1 ORN99 = JP D2 ORN199 (GIM md5
57538150…). O cartão image_ornament/ORN199 (槇島沙織) NÃO entra: mantido original por decisão definitiva (29/11)."""
import hashlib
from pathlib import Path
IF = Path(__file__).resolve().parent.parent; G = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_g.tsv"; H = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_h.tsv"
assert hashlib.sha256(G.read_bytes()).hexdigest() == "ffd6aaacce39482583ebe67ed3c4388d219ea237af16692e0a47b418e90375ae"
assert not H.exists(), "22NOV_h já existe"
REL = "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/ORN199_main_CUIDADO_reuso_D1_ORN99.png"; b = (IF.parent.parent / REL).read_bytes()
assert hashlib.md5(b).hexdigest() == "cd26288433d87f7dc9746bfc8efa8779"
t = G.read_text(encoding="utf-8"); assert "image_main/ORN199.gim" not in t
linha = ["2", "image_main/ORN199.gim", "Reuso do D1 (29/11)", "", REL, "/home/mike/Documentos/Oreimo/" + REL, hashlib.md5(b).hexdigest(), hashlib.sha256(b).hexdigest(),
         "APROVADO — reuso direto autorizado pelo Mike (29/11) do 'CUIDADO!' do D1 image_main/ORN99 (aprovado no PPSSPP 26/10, mantido no encerramento 30/10); "
         "JP idêntico pixel a pixel; fonte, tamanho, cores, contornos e transparência preservados (textura decodificada do GIM entregue, 134 cores)",
         "D1: visto no PPSSPP (HUD da Fuga, bateria55); D2: não testado no jogo",
         "RES.DAT: image_main/ORN199.gim (1 entrada no D2), formato do GIM JP (P8)",
         "ciclo PNG→GIM no formato do D2 = GIM byte a byte igual ao aprovado do D1 (md5 3d5c6432c689f9a7016cc7fc9064217d); folha folhas/ORN199_WARNING_reuso_D1_29nov.png"]
H.write_text(t.rstrip("\n") + "\n" + "\t".join(linha) + ("\n" if t.endswith("\n") else ""), encoding="utf-8"); H.chmod(0o444)
print(H, "sha256", hashlib.sha256(H.read_bytes()).hexdigest())
