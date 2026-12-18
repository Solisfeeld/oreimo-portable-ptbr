#!/usr/bin/env python3
"""E2 — auditoria de TODOS os tipos de bloco dos OBJs de cena (D1 e D2, JP e EN) × tipos tratados pelo extrator (06/12/2026).

Só leitura. Para cada tipo: nº de blocos, de cenas, se o parser conhece o layout de texto (TEXT_LAYOUT), se o extrator/alinhador
o extrai (GAME_TEXT_TYPES) e se há texto japonês (UTF-16LE com kana/kanji) dentro de blocos de tipo NÃO extraído — varredura
bruta, independente do layout conhecido. Para os blocos com texto não extraído: cena, índice, texto JP, texto EN no mesmo índice
(quando a estrutura bate) e se o texto aparece na ISO de teste/F14 (D2) ou na entrega (D1) como JP.

Saídas em AG/P07_falas_tipo104/auditoria_tipos/:
  TIPOS_BLOCO_D1_D2.tsv   — tabela por disco × tipo
  TEXTO_NAO_EXTRAIDO.tsv  — um bloco por linha (texto JP/EN; sem PT)
"""
import collections
import csv
import re
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
import oreimo_script as osc  # noqa: E402
import isofs  # noqa: E402

SAI = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/P07_falas_tipo104/auditoria_tipos"
JP_CHAR = re.compile(r"[぀-ヿ一-鿿！-～　-〿]")
FINAIS = {
    "1": ("entrega", ROOT / "entrega/Oreimo_Disco1_PTBR.iso"),
    "2": ("22NOV_ap", ROOT / "build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso"),
}


def strings_utf16(raw: bytes, minimo=2):
    """sequências UTF-16LE (alinhadas em 2) com pelo menos `minimo` caracteres japoneses."""
    out = []
    for al in (0, 1):
        s = raw[al:]
        s = s[:len(s) // 2 * 2]
        txt = s.decode("utf-16-le", errors="replace")
        for m in re.finditer(r"[^\x00-\x1f�]{2,}", txt):
            t = m.group(0)
            if len(JP_CHAR.findall(t)) >= minimo:
                out.append(t)
    return out


def main():
    SAI.mkdir(parents=True, exist_ok=True)
    linhas_tipos, linhas_txt = [], []
    for disco in ("1", "2"):
        rds = {v: osc.ResDat.load(ROOT / f"build/extraido/disco{disco}_{v}/RES.DAT") for v in ("jp", "en")}
        rot, iso = FINAIS[disco]
        rd_fim = osc.ResDat(isofs.read_file(str(iso), "/PSP_GAME/INSDIR/RES.DAT"))
        cont = collections.Counter()
        cenas = collections.defaultdict(set)
        com_jp = collections.Counter()
        for n in rds["jp"].scene_names():
            o = osc.parse_obj(rds["jp"].obj(n))
            try:
                oe = osc.parse_obj(rds["en"].obj(n))
            except KeyError:
                oe = None
            try:
                of = osc.parse_obj(rd_fim.obj(n))
            except KeyError:
                of = None
            textos_fim = {b.text for b in of.blocks if b.text} if of else set()
            for i, b in enumerate(o.blocks):
                cont[b.type] += 1
                cenas[b.type].add(n)
                if b.type in osc.GAME_TEXT_TYPES:
                    continue
                ss = [b.text] if b.text and JP_CHAR.search(b.text) else strings_utf16(b.raw[6:])
                if not ss:
                    continue
                com_jp[b.type] += 1
                en = ""
                if oe and i < len(oe.blocks) and oe.blocks[i].type == b.type:
                    eb = oe.blocks[i]
                    en = eb.text if eb.text is not None else " | ".join(strings_utf16(eb.raw[6:], 0))
                fim = "JP na versão final" if any(s in textos_fim for s in ss) else "?"
                if of is not None and b.text is not None:
                    fim_txt = [fb.text for fb in of.blocks if fb.type == b.type]
                    fim = "JP na versão final" if b.text in fim_txt else "texto diferente na versão final"
                linhas_txt.append([disco, n, i, b.type, getattr(b, "msg_id", "") or "", " | ".join(ss), en, rot, fim])
        for t in sorted(cont):
            linhas_tipos.append([disco, t, cont[t], len(cenas[t]), "sim" if t in osc.TEXT_LAYOUT else "não",
                                 "sim" if t in osc.GAME_TEXT_TYPES else "não", com_jp.get(t, 0)])
    with open(SAI / "TIPOS_BLOCO_D1_D2.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["disco", "tipo", "blocos", "cenas", "layout_texto_conhecido", "extraido_para_traducao", "blocos_com_texto_JP_nao_extraido"])
        w.writerows(linhas_tipos)
    with open(SAI / "TEXTO_NAO_EXTRAIDO.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE, escapechar="\\")
        w.writerow(["disco", "cena", "bloco", "tipo", "msg_id", "texto_jp", "texto_en_mesmo_indice", "versao_final", "estado_na_versao_final"])
        w.writerows(linhas_txt)
    for l in linhas_tipos:
        if l[6] or l[1] in osc.TEXT_LAYOUT:
            print(*l)
    print("blocos com texto JP não extraído:", len(linhas_txt))


if __name__ == "__main__":
    main()
