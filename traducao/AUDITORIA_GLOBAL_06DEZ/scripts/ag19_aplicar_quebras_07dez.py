#!/usr/bin/env python3
"""AG19 — aplicação OFICIAL das 3 quebras autorizadas pelo Mike (07/12/2026, noite, item 1).
Altera só a linha PT: das 3 unidades; acrescenta exclusivamente ＿ (no @73 o ＿ ocupa o lugar do espaço entre "Angel" e
"Ayase-tan", que é onde a linha já quebraria). Verifica: (a) só 3 linhas do conjunto de arquivos mudam; (b) o PT novo sem ＿
é igual ao antigo (no @73, ＿ → espaço); (c) JP/EN/ES/NT/ST e as demais unidades idênticos (tradfile); (d) larguras ≤ 484 u.
Backup em PF/_HISTORICO/AG19_QUEBRAS_OFICIAL_07DEZ/. Idempotente: recusa se já aplicado. Uso: ag19_aplicar_quebras_07dez.py [--aplicar]"""
import hashlib, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
import construir as C  # noqa
import tradfile  # noqa
CEN = ROOT / "traducao/disco2/cenas"
BK = ROOT / "traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/AG19_QUEBRAS_OFICIAL_07DEZ"
OUT = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/AG19_linhas_largas_07dez/aplicacao_oficial"
TROCAS = [  # (cena, idx, PT antigo, PT novo, ＿ substitui espaço?)
    ("_KIFK_0015A", 108, "｛130：Aaaaaah——!＿Drooooooooooooooga～～～～～～～～～～～～～～!｝",
     "｛130：Aaaaaah——!＿Drooooooooooooooga～～～～～～～＿～～～～～～～!｝", False),
    ("_BKIR_0018A", 111, "Morramorramorramorramorramorramorramorraaa——!!!!",
     "Morramorramorramorra＿morramorramorramorraaa——!!!!", False),
    ("_FAYA_0006G", 73, "｛140：Chegou a Lovely My Angel Ayase-tan!!｝",
     "｛140：Chegou a Lovely My Angel＿Ayase-tan!!｝", True),
]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
aplicar = "--aplicar" in sys.argv
rel = ["cena\tidx\tsha256_antes\tsha256_depois\tPT_antes\tPT_depois\tlarguras_antes_u\tlarguras_depois_u"]
for cena, idx, old, new, esp in TROCAS:
    if esp:
        assert new.count("＿") == 1 and new.replace("＿", " ") == old, cena
    else:
        assert any(new[:i] + new[i + 1:] == old for i, ch in enumerate(new) if ch == "＿"), cena
    f = CEN / f"{cena}.txt"
    txt = f.read_text(encoding="utf-8")
    linha_old, linha_new = f"PT: {old}\n", f"PT: {new}\n"
    if txt.count(linha_new) == 1 and txt.count(linha_old) == 0:
        print("já aplicado:", cena, idx); continue
    assert txt.count(linha_old) == 1, (cena, "PT antigo não encontrado exatamente 1 vez")
    ent_a = {e.idx: e for e in tradfile.parse(f)[1]}
    e = ent_a[idx]; assert e.pt == old, (cena, e.pt)
    sp = bool(e.speaker_jp)
    la = [[C.width(l, sp) for l in cx] for cx in C.layout(old, sp)]
    ln = [[C.width(l, sp) for l in cx] for cx in C.layout(new, sp)]
    assert max(max(c) for c in ln) <= 484, (cena, ln)
    h0 = sha(f)
    if aplicar:
        BK.mkdir(parents=True, exist_ok=True)
        dst = BK / f.name
        if not dst.exists():
            shutil.copy2(f, dst)
        assert sha(dst) == h0
        tmp = f.with_suffix(".tmp_ag19"); tmp.write_text(txt.replace(linha_old, linha_new), encoding="utf-8"); tmp.replace(f)
        ent_d = {x.idx: x for x in tradfile.parse(f)[1]}
        assert ent_a.keys() == ent_d.keys()
        for k in ent_a:
            a, d = ent_a[k], ent_d[k]
            for att in ("jp", "en", "es", "hb", "msg_id", "type", "speaker_jp", "pt", "st", "nt"):
                va, vd = getattr(a, att, None), getattr(d, att, None)
                if k == idx and att == "pt":
                    assert vd == new
                else:
                    assert va == vd, (cena, k, att)
        h1 = sha(f)
    else:
        h1 = "(simulação)"
    rel.append(f"{cena}\t{idx}\t{h0}\t{h1}\t{old}\t{new}\t{la}\t{ln}")
    print(cena, idx, la, "->", ln)
if aplicar:
    (OUT / "APLICACAO_AG19.tsv").write_text("\n".join(rel) + "\n", encoding="utf-8")
    (BK / "LEIA-ME.txt").write_text("Backup das 3 cenas do D2 antes da aplicação oficial das quebras do AG19 (07/12/2026, autorização do Mike).\n"
        "Script: traducao/AUDITORIA_GLOBAL_06DEZ/scripts/ag19_aplicar_quebras_07dez.py. Relatório: AG19_linhas_largas_07dez/aplicacao_oficial/.\n", encoding="utf-8")
