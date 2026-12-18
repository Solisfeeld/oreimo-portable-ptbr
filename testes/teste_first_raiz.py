#!/usr/bin/env python3
"""Teste offline do mecanismo de integração first.dat / raiz da ISO (ferramentas/first_raiz.py) — não grava nada, não gera ISO.
  build/venv/bin/python testes/teste_first_raiz.py
Confere, nos dois discos e nas duas bases (first.dat JP e EN extraídos):
  * troca de logo/tt_cesa.gim pela candidata de créditos: só essa entrada muda; GPDA múltiplo de 0x800; seekmap idêntico;
    a textura decodificada do first.dat novo = o PNG (px visíveis); sem opções → first.dat idêntico; chave inexistente → erro;
  * raiz da ISO: ICON0.PNG / PIC1.PNG existem na ISO-base e as candidatas têm o tamanho do original extraído.
"""
import gzip, sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "ferramentas"))
import first_raiz  # noqa: E402
from oreimo_core import gpda, seekmap  # noqa: E402
from oreimo_core.vendor_gim.gim import gim2png  # noqa: E402
import construir  # noqa: E402

CAND = ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas"
CHAVE = "logo/tt_cesa.gim"
ok = falhas = 0


def confere(cond, msg):
    global ok, falhas
    if cond:
        ok += 1
    else:
        falhas += 1
        print("  FALHA:", msg)


def entradas(blob, caminho=""):
    out = {}
    for x in gpda.parse_gpda(blob):
        d = blob[x.data_offset:x.data_offset + x.data_size]; c = f"{caminho}/{x.name.strip()}" if caminho else x.name.strip()
        if d[:4] == b"GPDA":
            out.update(entradas(d, c))
        else:
            out[c] = d
    return out


for d in ("1", "2"):
    png = CAND / f"d{d}/first_dat__logo__tt_cesa.gim.png"
    for base in ("jp", "en"):
        f = ROOT / f"build/extraido/disco{d}_{base}/first.dat"
        if not f.exists():
            print(f"(sem {f.relative_to(ROOT)}; pulado)"); continue
        first = f.read_bytes()
        novo, rep = first_raiz.trocar_first(first, {CHAVE: png})
        confere(rep == [CHAVE], f"D{d} {base}: entradas trocadas = {rep}")
        confere(len(novo) % 0x800 == 0, f"D{d} {base}: tamanho {len(novo)} não é múltiplo de 0x800")
        a, b = entradas(first), entradas(novo)
        confere(list(a) == list(b), f"D{d} {base}: lista de entradas mudou")
        confere(all(a[k] == b[k] for k in a if k != CHAVE), f"D{d} {base}: outra entrada mudou")
        confere(seekmap.extract_text(first) == seekmap.extract_text(novo), f"D{d} {base}: seekmap mudou")
        g = b[CHAVE]; g = gzip.decompress(g) if g[:2] == b"\x1f\x8b" else g
        with gim2png(g, SimpleNamespace(verbose=False)) as im:
            dec = np.array(im.convert("RGBA"))
        ref = np.array(Image.open(png).convert("RGBA"))
        vis = lambda x: np.where(x[..., 3:] == 0, 0, x)
        confere(dec.shape == ref.shape and not (vis(dec) != vis(ref)).any(), f"D{d} {base}: textura decodificada ≠ PNG")
        confere(first_raiz.trocar_first(first, {})[0] == first, f"D{d} {base}: sem opções o first.dat mudou")
        try:
            first_raiz.trocar_first(first, {"logo/nao_existe.gim": png}); confere(False, "chave inexistente aceita")
        except KeyError:
            confere(True, "")
        print(f"D{d} first.dat {base}: {len(first):,} → {len(novo):,} bytes; só {CHAVE} mudou")

for d, itens in (("1", {"/PSP_GAME/ICON0.PNG": CAND / "d1/ICON0.PNG", "/PSP_GAME/PIC1.PNG": CAND / "d1/PIC1.PNG"}),
                 ("2", {"/PSP_GAME/PIC1.PNG": CAND / "d2/PIC1.PNG"})):
    for base in ("jp", "en"):
        iso = construir.ISOS[d][base]
        if not Path(iso).exists():
            print(f"(sem ISO {base} do D{d}; pulado)"); continue
        r = first_raiz.raiz(itens, iso, ROOT / f"build/extraido/disco{d}_jp")
        confere(set(r) == set(itens) and all(r[k] == Path(v).read_bytes() for k, v in itens.items()), f"D{d} {base}: raiz")
        print(f"D{d} raiz da ISO ({base}): {sorted(r)} conferidos")

print(f"{ok} verificações OK, {falhas} falhas")
sys.exit(1 if falhas else 0)
