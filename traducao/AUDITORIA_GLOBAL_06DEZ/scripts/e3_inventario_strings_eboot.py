#!/usr/bin/env python3
"""E3 — inventário das strings Shift-JIS com japonês nos EBOOTs (D1 e D2): JP decifrado, EN decifrado e o EBOOT das ISOs PT
(D1 entregue; D2 de teste 22NOV_ap). Só leitura.

Uma "string" = sequência terminada em 0x00 que decodifica em cp932 e tem ≥1 caractere de 2 bytes kana/kanji/símbolo JP.
Para cada uma: offset, texto JP, texto no mesmo offset no EN e na ISO PT (mesmo tamanho de arquivo → mesmo offset; senão, busca
pelo texto), e classificação heurística (formato, mensagem de sistema, debug, nome de arquivo).
Saída: AG/P04_sim_nao/E3_eboot/STRINGS_JP_EBOOT_D1_D2.tsv
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
import isofs  # noqa: E402

SAI = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/P04_sim_nao/E3_eboot"
EB = ROOT / "build/eboot"
DISCOS = {
    "1": dict(jp=EB / "EBOOT_jp_dec.elf", en=EB / "EBOOT_en_dec.elf", iso=ROOT / "entrega/Oreimo_Disco1_PTBR.iso"),
    "2": dict(jp=EB / "disco2/EBOOT_jp_dec.elf", en=EB / "disco2/EBOOT_en_dec.elf",
              iso=ROOT / "build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso"),
}
TABELA = {"1": (0x23B870, 0x23B870 + 2 * 0x10000), "2": None}   # tabela código→Unicode (não é texto)
JP2 = re.compile(r"[぀-ヿ一-鿿　-〿！-～‐-⌒■-♯]")


def strings(d: bytes):
    out = []
    i, n = 0, len(d)
    while i < n:
        j = d.find(b"\0", i)
        if j < 0:
            break
        seg = d[i:j]
        if len(seg) >= 2 and any(b >= 0x81 for b in seg):
            # recua para o início real (o segmento começa depois do zero anterior)
            try:
                t = seg.decode("cp932")
                kana = len(re.findall(r"[\u3040-\u30ff]", t))
                jpn = len(JP2.findall(t))
                meia = re.search(r"[\uff61-\uff9f]", t)
                if (not meia and kana >= 2 and jpn >= 0.5 * len(t.replace(" ", ""))
                        and all(c.isprintable() or c in "\n\t" for c in t)):
                    out.append((i, t))
            except UnicodeDecodeError:
                pass
        i = j + 1
    return out


def classe(t):
    if "%" in t:
        return "formato (printf)"
    if re.search(r"\.(pgf|dat|bin|png|gim|pmf|at3|prx)|disc0:|ms0:|host0:", t, re.I):
        return "caminho/arquivo"
    if re.search(r"[A-Za-z_]{4,}", t) and not re.search(r"[぀-ヿ]", t):
        return "misto (provável depuração)"
    return "texto"


def main():
    SAI.mkdir(parents=True, exist_ok=True)
    linhas = []
    for disco, c in DISCOS.items():
        jp, en = c["jp"].read_bytes(), c["en"].read_bytes()
        pt = isofs.read_file(str(c["iso"]), "/PSP_GAME/SYSDIR/EBOOT.BIN")
        for off, t in strings(jp):
            if TABELA[disco] and TABELA[disco][0] <= off < TABELA[disco][1]:
                continue
            def no(d):
                if len(d) >= off + 1:
                    k = d.find(b"\0", off)
                    try:
                        return d[off:k].decode("cp932")
                    except UnicodeDecodeError:
                        return d[off:k].hex()
                return ""
            t_en = no(en) if len(en) == len(jp) else "(tamanho diferente)"
            t_pt = no(pt) if len(pt) == len(jp) else ("(EBOOT PT = base EN)" if len(pt) == len(en) and no(en) else "?")
            if len(pt) == len(en) and len(pt) != len(jp):
                # D1: EBOOT PT parte do EN; procurar a mesma string JP no PT
                k = pt.find(t.encode("cp932") + b"\0")
                t_pt = "JP presente" if k >= 0 else "não encontrada (traduzida/removida no EN)"
            linhas.append([disco, f"0x{off:06x}", len(t.encode("cp932")), classe(t), t, t_en,
                           t_pt, "sim" if t_pt == t or t_pt == "JP presente" else "não"])
    with open(SAI / "STRINGS_JP_EBOOT_D1_D2.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE, escapechar="\\")
        w.writerow(["disco", "offset_jp", "bytes", "classe", "texto_jp", "mesmo_offset_EN", "na_ISO_PT", "JP_na_ISO_PT"])
        w.writerows(linhas)
    import collections
    print(collections.Counter((l[0], l[3], l[7]) for l in linhas))


if __name__ == "__main__":
    main()
