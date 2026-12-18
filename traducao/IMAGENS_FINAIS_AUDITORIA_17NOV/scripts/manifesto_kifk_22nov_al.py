#!/usr/bin/env python3
"""Manifesto 22NOV_al (01/12): = 22NOV_ak +
* KIFK_0028TD: versão final APROVADA pelo Mike (01/12) — candidatas/d2/acabamento_01dez/KIFK_0028TD_acab_01dez.png (ilha de 2 px → branco; ponto verde
  original do □ = RGBA do JP); coluna original_jp COMPLETADA ("image_tukkomi/KIFK_0028TD.gim": estava vazia e deixava o balão fora das auditorias);
  aprovação anterior preservada + aprovação de 01/12;
* KIFK_0030TA (reservado) APROVADO DEFINITIVO (Mike, 01/12) — candidatas/d2/degraus_01dez/KIFK_0030TA_final_01dez.png (traço esbranquiçado à direita do
  último "o" — (340–341, 71) f7 → e2, degradê do miolo); LINHA NOVA no fim.
NÃO entram: as 14 candidatas de degraus pontuais em balões já aprovados (aguardam o Mike) e nada do D1. Demais linhas byte a byte."""
import hashlib
from pathlib import Path
IF = Path(__file__).resolve().parents[1]; ROOT = IF.parents[1]; C = "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2"
AK = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_ak.tsv"; AL = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_al.tsv"
assert hashlib.sha256(AK.read_bytes()).hexdigest() == "739d33c32ae4f8ddb3dcdc2f403a9002b67df92feb929bfd426c7736d4b1df79"
assert not AL.exists()
md5 = lambda b: hashlib.md5(b).hexdigest()
linhas = AK.read_text(encoding="utf-8").rstrip("\n").split("\n"); out = []; feito = 0; modelo = None
for l in linhas:
    c = l.split("\t")
    if len(c) >= 12 and c[:2] == ["2", "KIFK_0028TD.gim"]:
        assert c[3] == "" and md5(Path(c[5]).read_bytes()) == c[6]
        rel = f"{C}/acabamento_01dez/KIFK_0028TD_acab_01dez.png"; p = ROOT / rel; b = p.read_bytes(); assert p.stat().st_mode & 0o222 == 0
        ant = c[6]; c[3] = "image_tukkomi/KIFK_0028TD.gim"; c[4], c[5], c[6], c[7] = rel, str(p), md5(b), hashlib.sha256(b).hexdigest()
        c[8] = c[8] + " | APROVADO DEFINITIVO (Mike, 01/12): versão final do acabamento (ilha de 2 px; ponto verde original do □ = JP)"
        c[11] = (c[11] + f" | 22NOV_al: acabamento final (3 px); original_jp completado; anterior md5 {ant}").strip(" |"); feito += 1
    if len(c) >= 12 and c[:2] == ["2", "CKUR_0016TC.gim"]:
        modelo = list(c)
    out.append("\t".join(c))
assert feito == 1 and not any(l.split("\t")[1:2] == ["KIFK_0030TA.gim"] for l in out)
rel = f"{C}/degraus_01dez/KIFK_0030TA_final_01dez.png"; p = ROOT / rel; b = p.read_bytes(); assert p.stat().st_mode & 0o222 == 0
nova = ["2", "KIFK_0030TA.gim", "E. balões de réplica", "image_tukkomi/KIFK_0030TA.gim", rel, str(p), md5(b), hashlib.sha256(b).hexdigest(),
        "APROVADO DEFINITIVO (Mike, 01/12): versão final — 'Jogo erótico'; faixa branca, degradê do fundo, contorno original = RGBA do JP, traço à direita do 'o' corrigido",
        "não testado no jogo (só textura; folhas 1×/3×/6× e 12×/24×)", modelo[10].replace("CKUR_0016TC", "KIFK_0030TA"),
        "22NOV_al: balão reservado (29/11) → v1 + faixa + degradê do fundo + acabamento do contorno + degrau pontual 01/12; linha nova"]
assert "0016TC" not in "\t".join(nova)
AL.write_text("\n".join(out) + "\n" + "\t".join(nova), encoding="utf-8"); AL.chmod(0o444)
print(AL, "sha256", hashlib.sha256(AL.read_bytes()).hexdigest())
