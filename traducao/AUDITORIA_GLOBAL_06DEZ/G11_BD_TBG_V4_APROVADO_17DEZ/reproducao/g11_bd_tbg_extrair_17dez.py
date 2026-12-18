#!/usr/bin/env python3
"""G-11 (17/12/2026) — extrai image_block/title/bd_tbg.gim (só leitura) de: D1 JP, D1 EN, D2 JP, D2 EN (build/extraido) e da ISO de
ENTREGA do D1 (PT vigente), e decodifica para PNG em AG/G11_BD_TBG_V3_D1_17DEZ/texturas/. Nada é alterado."""
import gzip, hashlib, io, json, sys
from pathlib import Path
from types import SimpleNamespace
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
import isofs  # noqa: E402
from imagens import _entradas  # noqa: E402
from oreimo_core.vendor_gim.gim import gim2png  # noqa: E402
OUT = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/G11_BD_TBG_V3_D1_17DEZ/texturas"
ALVO = ["image_block", "title", "bd_tbg.gim"]


def achar(blob, partes):
    if blob[:2] == b"\x1f\x8b":
        blob = gzip.decompress(blob)
    if not partes:
        return blob
    for nome, o, s in _entradas(blob):
        n = nome.strip()
        if n == partes[0] or n.rstrip(".gz") == partes[0] or n == partes[0] + ".gz":
            return achar(blob[o:o + s], partes[1:])
    # nível intermediário sem o nome exato (ex. pacote image_block.gpda): tenta prefixo
    for nome, o, s in _entradas(blob):
        if nome.strip().startswith(partes[0]):
            return achar(blob[o:o + s], partes[1:])
    raise KeyError(partes)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    fontes = {"D1_JP": ROOT / "build/extraido/disco1_jp/RES.DAT", "D1_EN": ROOT / "build/extraido/disco1_en/RES.DAT",
              "D2_JP": ROOT / "build/extraido/disco2_jp/RES.DAT", "D2_EN": ROOT / "build/extraido/disco2_en/RES.DAT",
              "D1_PT_vigente_entrega": (ROOT / "entrega/Oreimo_Disco1_PTBR.iso", "/PSP_GAME/INSDIR/RES.DAT")}
    rel = {}
    for k, f in fontes.items():
        blob = isofs.read_file(*f) if isinstance(f, tuple) else f.read_bytes()
        gim = achar(blob, ALVO)
        with gim2png(gim, SimpleNamespace(verbose=False)) as im:
            im.convert("RGBA").save(OUT / f"{k}_bd_tbg.png")
            rel[k] = {"gim_md5": hashlib.md5(gim).hexdigest(), "tamanho": im.size, "modo_gim": im.mode}
    json.dump(rel, open(OUT / "extracao.json", "w"), indent=1)
    print(json.dumps(rel))


if __name__ == "__main__":
    main()
