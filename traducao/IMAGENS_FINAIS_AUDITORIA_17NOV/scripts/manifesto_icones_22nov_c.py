#!/usr/bin/env python3
"""MANIFESTO 22/11_c = 22/11_b + ícones de salvamento/instalação APROVADOS (versões finais com o círculo 'Disco') + selos V4
(autorizado pelo Mike, 22/11). O 22/11_b (e os anteriores) ficam intactos (somente leitura).
  * ISO:PSP_GAME/ICON0.PNG (D1, D2)            → _ICONES_FINAIS_22nov/D?_raiz_ICON0_FINAL_APROVADO_22nov.png   (destino novo)
  * ISO:PSP_GAME/INSDIR/ICON0.PNG (D1, D2)     → _ICONES_FINAIS_22nov/D?_INSDIR_ICON0_FINAL_APROVADO_22nov.png (D1: substitui a 18/11)
  * first.dat:save/ICON1.PNG (D1, D2)          → o MESMO arquivo do INSDIR/ICON0 (JP idêntico byte a byte)
  * first.dat:save/ICON0.PNG (D1, D2)          → _ICONES_FINAIS_22nov/D?_save_ICON0_FINAL_APROVADO_22nov.png
  * sg_title_disc.gim.gz (D1, D2)              → _DISCO/D?_sg_title_disc_PT_APROVADA_22nov.png (V4)
  * PIC1 (raiz e INSDIR): SEM mudança de estado (continua CANDIDATA); só uma nota sobre a aprovação PARCIAL do círculo.
    first.dat:save/PIC1.PNG NÃO entra (só depois da aprovação do PIC1 completo).
"""
import csv, hashlib, io
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo"); B = ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
ENT = B / "MANIFESTO_IMAGENS_FINAIS_22NOV_b.tsv"; SAI = B / "MANIFESTO_IMAGENS_FINAIS_22NOV_c.tsv"
FIN = "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/_ICONES_FINAIS_22nov"; DIS = "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/_DISCO"
GRUPO = "U. ícones de salvamento/instalação e selos (22/11)"; PPS = "não testado no jogo (só textura)"


def h(rel):
    b = (ROOT / rel).read_bytes(); return hashlib.md5(b).hexdigest(), hashlib.sha256(b).hexdigest()


def linha(d, rec, orig, rel, apr, dest, obs):
    md5, sha = h(rel)
    return dict(disco=d, recurso=rec, grupo=GRUPO, original_jp=orig, candidata_escolhida=rel, caminho_completo=str(ROOT / rel), md5=md5, sha256=sha,
                aprovacao_visual=apr, ppsspp=PPS, destino_integracao=dest, observacao=obs)


def main():
    assert hashlib.sha256(ENT.read_bytes()).hexdigest().startswith("3666e1b7")
    rows = list(csv.DictReader(io.StringIO(ENT.read_text(encoding="utf-8")), delimiter="\t")); campos = list(rows[0])
    novos = []
    for d in "12":
        n = d
        ins = f"{FIN}/D{d}_INSDIR_ICON0_FINAL_APROVADO_22nov.png"
        a_ins = (f"APROVADO (Mike, 22/11) — 'DADOS DE INSTALAÇÃO' (legenda aprovada em 18/11{' no D1' if d == '1' else ' do D1, na cor do D2'}) + círculo 'Disco {n}' (variante 1)")
        # INSDIR/ICON0: substitui a linha existente (D1) ou acrescenta (D2)
        alvo = [r for r in rows if r["disco"] == d and r["recurso"] == "ISO:PSP_GAME/INSDIR/ICON0.PNG"]
        nova = linha(d, "ISO:PSP_GAME/INSDIR/ICON0.PNG", "/PSP_GAME/INSDIR/ICON0.PNG", ins, a_ins, "raiz da ISO PSP_GAME/INSDIR/ICON0.PNG (PNG)",
                     "22/11 (manifesto c): versão FINAL com o círculo 'Disco' — mesmo arquivo de first.dat:save/ICON1.PNG" + (" (substitui a candidatas/d1/ICON0.PNG de 18/11, que continua aprovada como histórico)" if alvo else ""))
        if alvo:
            rows[rows.index(alvo[0])] = nova
        else:
            novos.append(nova)
        novos.append(linha(d, "first.dat:save/ICON1.PNG", "first.dat save/ICON1.PNG (= INSDIR/ICON0 JP byte a byte)", ins, a_ins,
                           "/PSP_GAME/USRDIR/first.dat › save/ICON1.PNG (PNG inteiro; exige a A3 com suporte a PNG no first.dat)", "mesmo arquivo da linha ISO:PSP_GAME/INSDIR/ICON0.PNG"))
        novos.append(linha(d, "first.dat:save/ICON0.PNG", "first.dat save/ICON0.PNG", f"{FIN}/D{d}_save_ICON0_FINAL_APROVADO_22nov.png",
                           f"APROVADO (Mike, 22/11) — 'DADOS DE SALVAMENTO' (VB: M2A x 100, ENTO +2, V x 86) + círculo 'Disco {n}' (variante 1)",
                           "/PSP_GAME/USRDIR/first.dat › save/ICON0.PNG (PNG inteiro; exige a A3 com suporte a PNG no first.dat)", "ícone dos dados salvos"))
        novos.append(linha(d, "ISO:PSP_GAME/ICON0.PNG", "/PSP_GAME/ICON0.PNG", f"{FIN}/D{d}_raiz_ICON0_FINAL_APROVADO_22nov.png",
                           f"APROVADO (Mike, 22/11) — só o círculo: 'Disc {n}' → 'Disco {n}' (variante 1); sem legenda, resto = JP",
                           "raiz da ISO PSP_GAME/ICON0.PNG (PNG; ícone do jogo)", "destino novo em 22/11 (o lettering do círculo é texto traduzível)"))
        novos.append(linha(d, "sg_title_disc.gim.gz", "image_title/image_title/sg_title_disc.gim.gz", f"{DIS}/D{d}_sg_title_disc_PT_APROVADA_22nov.png",
                           f"APROVADO (Mike, 22/11) — selo 'Disco {n}' V4 ('Disc' do EN + 'o', escala 0,89)", "RES.DAT image_title/image_title/sg_title_disc.gim.gz",
                           "decisão final 22/11: traduzir (a decisão intermediária de manter o EN foi substituída)"))
    for r in rows:
        if r["recurso"] in ("ISO:PSP_GAME/PIC1.PNG", "ISO:PSP_GAME/INSDIR/PIC1.PNG"):
            r["observacao"] += (" · 22/11 (manifesto c): APROVAÇÃO PARCIAL só do círculo 'Disco' (variante 1: candidatas/_DISCO_CIRCULOS/D" + r["disco"] +
                                "_PIC1_Disco_1_22nov.png); a IMAGEM COMPLETA não está aprovada; first.dat:save/PIC1.PNG só entra depois da aprovação")
    rows += novos
    o = io.StringIO(); w = csv.DictWriter(o, fieldnames=campos, delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(rows)
    assert not SAI.exists(), "o manifesto c já existe (não sobrescrever)"
    SAI.write_text(o.getvalue(), encoding="utf-8"); SAI.chmod(0o444)
    print(SAI, len(rows), "linhas (+", len(novos), "novas; 1 substituída);", hashlib.sha256(SAI.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
