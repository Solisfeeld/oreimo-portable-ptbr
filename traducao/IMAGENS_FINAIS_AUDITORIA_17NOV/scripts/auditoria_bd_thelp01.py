#!/usr/bin/env python3
"""AUDITORIA (20/11, só diagnóstico — nada é alterado) da tela de instruções do minijogo Block Kuzushi:
image_block/title/bd_thelp01.gim, nos dois discos. Fontes dos pixels:
  JP D1 / EN D1 / JP D2 / EN D2 = RES.DAT extraídos dos discos (build/extraido/*); PT-BR = a textura DENTRO das ISOs
  (entrega/Oreimo_Disco1_PTBR.iso e build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso), decodificada do GIM.
Medidas por campo (3 linhas de controle × 2 colunas + 8 itens), na resolução nativa, tinta = luminância × alfa:
  * caixa da tinta (lum > 90), linha de base (última linha com ≥ 25 % da tinta da linha mais cheia);
  * altura das MAIÚSCULAS = altura da 1ª letra do campo (sempre maiúscula sem acento; o "○" do EN é pulado);
  * altura-x = da 1ª linha com ≥ 50 % da tinta máxima até a base (faixa densa das minúsculas; acentos/cedilha não contam);
  * espessura das hastes = mediana das corridas horizontais de tinta forte (lum > 128) nas linhas da altura-x;
  * espaçamento = mediana dos vãos entre letras (colunas sem tinta, ≤ 3 px) e entre palavras (≥ 4 px);
  * cor = mediana dos pixels de núcleo (lum > 200); antisserrilhado = fração de meio-tom (90–200) na tinta.
Saída: candidatas/_testes_BLOCO/auditoria_bd_thelp01.json (+ PNGs extraídos)
  build/venv/bin/python auditoria_bd_thelp01.py
"""
import gzip, json, sys, types
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent; SAI = OUT / "candidatas/_testes_BLOCO"
sys.path.insert(0, str(ROOT / "ferramentas"))
from oreimo_core import gpda  # noqa: E402
from oreimo_core.vendor_gim.gim import gim2png  # noqa: E402
import isofs  # noqa: E402

ALVO = "image_block/title/bd_thelp01.gim"
FONTES = {"D1_JP": ROOT / "build/extraido/disco1_jp/RES.DAT", "D1_EN": ROOT / "build/extraido/disco1_en/RES.DAT",
          "D2_JP": ROOT / "build/extraido/disco2_jp/RES.DAT", "D2_EN": ROOT / "build/extraido/disco2_en/RES.DAT",
          "D1_PT": ("iso", ROOT / "entrega/Oreimo_Disco1_PTBR.iso"), "D2_PT": ("iso", ROOT / "build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso")}
CAMPOS_EN = ["D-Pad", "Move Paddle", "○ Button", "Launch Ball", "START Button", "Quit Game", "Get 1-up!", "Ball Penetrates Blocks!",
             "Paddle Becomes Wider!", "Paddle Speeds Up!", "Paddle Becomes Sticky!", "Ball Multiplier!", "Ball Speeds Up!", "Ball-saving Barrier (3 times)!"]
CAMPOS_PT = ["Direcionais", "Mover a raquete", "Botão ○", "Lançar a bola", "Botão START", "Pausar o jogo", "Ganha uma raquete extra!",
             "A bola atravessa os blocos!", "A raquete fica mais comprida!", "A raquete fica mais rápida!?", "A bola gruda na raquete!",
             "A bola se divide!", "A bola fica mais rápida!?", "Uma barreira impede a bola de cair 3 vezes!"]
CAMPOS_JP = ["方向キー", "パドルの移動", "○ボタン", "ボールの発射", "STARTボタン", "ゲームの中断", "パドルが一機増えるぜ！", "ボールがブロックを貫通するようになるぞ！",
             "パドルが長くなるぞ！", "パドルのスピードが速くなるぞ！？", "パドルにボールが吸着するぞ！", "ボールが分裂するぞ！", "ボールのスピードが速くなるぞ！？",
             "ボールが３回落ちなくなるバリアを張るぞ！"]


def gim_do_res(blob):
    achado = []
    def walk(b, c0):
        for x in gpda.parse_gpda(b):
            d = b[x.data_offset:x.data_offset + x.data_size]; n = x.name.strip(); c = f"{c0}/{n}" if c0 else n
            if d[:4] == b"GPDA":
                walk(d, c)
            elif c == ALVO:
                achado.append(gzip.decompress(d) if d[:2] == b"\x1f\x8b" else d)
    walk(blob, ""); return achado[0]


def carregar(nome, fonte):
    if isinstance(fonte, tuple):
        blob = isofs.ler_arquivo(fonte[1], "/PSP_GAME/INSDIR/RES.DAT") if hasattr(isofs, "ler_arquivo") else None
        if blob is None:
            tmp = SAI / f"_{nome}_RES.DAT"
            if not tmp.exists():
                import subprocess
                subprocess.run([sys.executable, str(ROOT / "ferramentas/isofs.py"), "extrair", str(fonte[1]), "/PSP_GAME/INSDIR/RES.DAT", str(tmp)], check=True,
                               capture_output=True)
            blob = tmp.read_bytes()
    else:
        blob = fonte.read_bytes()
    g = gim_do_res(blob)
    with gim2png(g, types.SimpleNamespace(verbose=False)) as im:
        im = im.convert("RGBA"); im.save(SAI / f"{nome}.png"); return np.array(im).astype(float), g


def campos(lum):
    """faixas de linhas e, nas 3 primeiras, as duas colunas"""
    ink = lum > 90; rows = np.where(ink[:, 150:480].any(1))[0]
    grupos = np.split(rows, np.where(np.diff(rows) > 1)[0] + 1); out = []
    for k, g in enumerate(grupos):
        y0, y1 = int(g[0]), int(g[-1])
        if k < 3:
            out += [(y0, y1, 150, 246), (y0, y1, 247, 480)]
        else:
            out.append((y0, y1, 150, 480))
    return out


def medir(lum, rgb, y0, y1, x0, x1, pular_simbolo=False):
    sub = lum[y0:y1 + 1, x0:x1]; ink = sub > 90; forte = sub > 128
    xs = np.where(ink.any(0))[0]; X0, X1 = x0 + xs.min(), x0 + xs.max()
    prof = ink.sum(1); base = y0 + max(i for i in range(len(prof)) if prof[i] >= 0.25 * prof.max())
    topo_x = y0 + min(i for i in range(len(prof)) if prof[i] >= 0.5 * prof.max())
    # colunas → segmentos (letras/grupos), vãos
    col = ink.any(0)[xs.min():xs.max() + 1]; segs = []; i = 0
    while i < len(col):
        if col[i]:
            s = i
            while i < len(col) and col[i]:
                i += 1
            segs.append((s, i - 1))
        else:
            i += 1
    vaos = [segs[k + 1][0] - segs[k][1] - 1 for k in range(len(segs) - 1)]
    letras = [v for v in vaos if v <= 3]; palavras = [v for v in vaos if v >= 4]
    s0 = segs[1] if (pular_simbolo and len(segs) > 1) else segs[0]
    c = forte[:, xs.min() + s0[0]: xs.min() + s0[1] + 1]; r = np.where(c.any(1))[0]
    alt_maius = int(r.max() - r.min() + 1) if len(r) else None
    corr = []
    for yy in range(topo_x - y0, base - y0 + 1):
        n = 0
        for v in list(forte[yy]) + [False]:
            if v:
                n += 1
            elif n:
                corr.append(n); n = 0
    nucleo = sub > 200; meio = (sub > 90) & (sub <= 200)
    cor = np.median(rgb[y0:y1 + 1, x0:x1][nucleo], 0) if nucleo.any() else None
    return dict(caixa=[int(X0), int(y0 + np.where(ink.any(1))[0].min()), int(X1), int(y0 + np.where(ink.any(1))[0].max())], largura=int(X1 - X0 + 1),
                base=int(base), altura_maiuscula=alt_maius, altura_x=int(base - topo_x + 1), haste=float(np.median(corr)) if corr else None,
                vao_letras=float(np.median(letras)) if letras else None, vao_palavras=float(np.median(palavras)) if palavras else None,
                cor_nucleo=[int(v) for v in cor] if cor is not None else None, meio_tom=round(float(meio.sum() / ink.sum()), 2),
                px_tinta=int(ink.sum()))


def main():
    SAI.mkdir(parents=True, exist_ok=True); res = {}; md5 = {}
    import hashlib
    imgs = {}
    for nome, f in FONTES.items():
        a, g = carregar(nome, f); imgs[nome] = a; md5[nome] = hashlib.md5(g).hexdigest()
    for nome, a in imgs.items():
        lum = a[..., :3].mean(-1) * a[..., 3] / 255; rgb = a[..., :3]
        cs = campos(lum); textos = CAMPOS_PT if "PT" in nome else (CAMPOS_EN if nome == "D2_EN" else CAMPOS_JP)
        res[nome] = [dict(texto=t, **medir(lum, rgb, *c, pular_simbolo=(t.startswith("○")))) for t, c in zip(textos, cs)]
    passo = {n: [r[k + 1]["base"] - r[k]["base"] for k in range(len(r) - 1)] for n, r in res.items()}
    json.dump(dict(md5_gim=md5, campos=res, passo_entre_linhas=passo), open(SAI / "auditoria_bd_thelp01.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(md5, indent=0))
    for n in ("D2_EN", "D1_PT"):
        print(n)
        for r in res[n]:
            print(f"  {r['texto'][:34]:34s} larg {r['largura']:3d} base {r['base']:3d} MAIÚSC {r['altura_maiuscula']} x {r['altura_x']} haste {r['haste']} "
                  f"vão letras {r['vao_letras']} palavras {r['vao_palavras']} cor {r['cor_nucleo']} meio-tom {r['meio_tom']} caixa {r['caixa']}")


if __name__ == "__main__":
    main()
