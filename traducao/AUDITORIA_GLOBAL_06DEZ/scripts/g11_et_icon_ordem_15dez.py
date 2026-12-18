#!/usr/bin/env python3
"""G-11 / pedido do Mike de 15/12 (G-1): ordem do nome do minijogo nos ícones do menu Extras do D2.

Glossário (GLOSSARIO.md §7 e §8): 着せ替えブロック崩し = "quebra-blocos troca-roupa". As texturas aprovadas do D2 (v5,
`RETOMADA_CORRECOES_15NOV/scripts/extras_d2_v5.py`, com a correção E5 candidata A por cima) dizem TROCA-ROUPA / QUEBRA-BLOCOS.

Método (nenhum trabalho refeito; nada além da ordem muda):
  1. a mesma chamada que gerou a v5 (`extras_d2_v5.compor`, mesma base v4, mesma fonte, corpo 7,25, espaçamento −0,30 px,
     condensação até 44 px com haste mantida, bases 43/51, mesma cor e mesma paleta), só com as duas linhas trocadas:
     QUEBRA-BLOCOS / TROCA-ROUPA. Antes, a chamada original é refeita e tem de reproduzir a v5 aprovada byte a byte;
  2. a correção E5 candidata A exatamente como na etapa E5: RGB dos texels de alfa 0 → 255,255,255 (cor do JP);
  3. verificações: fora do rótulo do 1º ícone, idêntica pixel a pixel à textura vigente (v5 + E5 A); alfa 0 só com
     RGB 255,255,255; cores ⊆ paleta vigente; codificador da A3 (encode_to_gim P8) decodifica idêntico, sem aviso.
  4. folhas JP × EN × PT atual × PT corrigido, nativas (1×) e ampliadas ×8 sem suavização (vizinho mais próximo).

  g11_et_icon_ordem_15dez.py SAIDA
"""
import hashlib
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[3]
R15 = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV"
E5 = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/E5_TRANSPARENCIAS_07DEZ/candidatas"
sys.path.insert(0, str(R15 / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import extras_d2 as e2  # noqa: E402
import extras_d2_v5 as v5  # noqa: E402
from e5_transparencias_07dez import verificar_a3  # noqa: E402

FONTE_ROT = ROOT / "ferramentas/fontes/notosansjp"
ANTIGA = ("TROCA-ROUPA", "QUEBRA-BLOCOS")
NOVA = ("QUEBRA-BLOCOS", "TROCA-ROUPA")
TEX = {
    "et_icon": dict(rot=lambda o: [(0, o, e2.BLOCOS[0], True)], ap="2fb9b0b106194d8642c841835389a18f"),
    "et_icon2": dict(rot=lambda o: [(0, o, e2.BLOCOS[0], True), (6, ("CENÁRIOS", "EXTRAS"), e2.BLOCOS[6], False)],
                     ap="b3b776c7c6592ee745047bee53fcdd21"),
}


def md5(p):
    return hashlib.md5(Path(p).read_bytes()).hexdigest()


def carregar(p):
    return np.array(Image.open(p).convert("RGBA"))


def fonte(tam):
    for f in sorted(FONTE_ROT.glob("*.[ot]tf")):
        return ImageFont.truetype(str(f), tam)
    return ImageFont.load_default()


def sobre(a, fundo):
    b = Image.new("RGBA", (a.shape[1], a.shape[0]), fundo + (255,))
    b.alpha_composite(Image.fromarray(a, "RGBA"))
    return b.convert("RGB")


def folha(dest, titulo, itens, caixa, zoom, fundos):
    """itens [(rótulo, RGBA)]; caixa (x0, y0, x1, y1) recorte; zoom inteiro (vizinho mais próximo); uma coluna por fundo."""
    f, ft = fonte(14), fonte(16)
    x0, y0, x1, y1 = caixa
    w, h = (x1 - x0) * zoom, (y1 - y0) * zoom
    rot_w, pad = 190, 8
    W = rot_w + len(fundos) * (w + pad) + pad
    H = 30 + len(itens) * (h + pad) + pad
    o = Image.new("RGB", (W, H), (235, 235, 235))
    d = ImageDraw.Draw(o)
    d.text((pad, 6), titulo, fill=(0, 0, 0), font=ft)
    for i, (rot, a) in enumerate(itens):
        y = 30 + i * (h + pad)
        d.text((pad, y + h // 2 - 8), rot, fill=(0, 0, 0), font=f)
        for j, fu in enumerate(fundos):
            im = sobre(a[y0:y1, x0:x1], fu)
            o.paste(im.resize((w, h), Image.NEAREST), (rot_w + j * (w + pad), y))
    o.save(dest)


def main():
    sai = Path(sys.argv[1]).resolve(); sai.mkdir(parents=True, exist_ok=True)
    (sai / "candidatas").mkdir(exist_ok=True); (sai / "comparacao").mkdir(exist_ok=True)
    tmp = sai / "_tmp"; tmp.mkdir(exist_ok=True)
    rel = []
    for nome, cfg in TEX.items():
        base = R15 / f"recursos/d2_{nome}_v4.png"
        # 1a. a chamada original tem de reproduzir a v5 aprovada
        log = []
        v5.compor(base, tmp / "rep.png", cfg["rot"](ANTIGA), -0.3, log)
        rep_ok = md5(tmp / "rep.png") == cfg["ap"] == md5(R15 / f"recursos/d2_{nome}_v5.png")
        # 1b. a mesma chamada com a ordem nova
        log = []
        nova = v5.compor(base, tmp / "nova.png", cfg["rot"](NOVA), -0.3, log)
        # 2. E5 candidata A
        nova = nova.copy(); nova[nova[..., 3] == 0, :3] = 255
        cand = sai / f"candidatas/D2_{nome}_v6_ordem_QUEBRA-BLOCOS_TROCA-ROUPA_E5A.png"
        Image.fromarray(nova, "RGBA").save(cand)
        # 3. verificações
        vig_p = E5 / f"D2__image_title__image_title__{nome}.gim.gz__CANDIDATA_A.png"
        vig = carregar(vig_p)
        dif = (vig != nova).any(-1)
        ys, xs = np.where(dif)
        cx = e2.BLOCOS[0]
        zona = np.zeros_like(dif); zona[35:, max(0, int(cx - 30)):int(cx + 31)] = True
        fora = int((dif & ~zona).sum())
        transp = {tuple(int(v) for v in x) for x in nova[nova[..., 3] == 0][:, :3]}
        pal_v = {tuple(x) for x in vig.reshape(-1, 4)}; pal_n = {tuple(x) for x in nova.reshape(-1, 4)}
        _, _, _, a3_ok = verificar_a3(nova, vig)
        rel.append(dict(nome=nome, rep_v5=rep_ok, cand=cand, md5=md5(cand), sha=hashlib.sha256(cand.read_bytes()).hexdigest(),
                        vig=vig_p, md5_vig=md5(vig_p), px=int(dif.sum()), caixa=(int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())),
                        fora=fora, transp=transp, cores=len(pal_n), sub=pal_n <= pal_v, a3=a3_ok, log=log))
        # 4. folhas
        jp = carregar(ROOT / f"build/imagens/disco2/jp/image_title__image_title__{nome}.gim.gz.png")
        en = carregar(ROOT / f"build/imagens/disco2/en/image_title__image_title__{nome}.gim.gz.png")
        itens = [("JP", jp), ("EN", en), ("PT atual (v5 + E5 A)", vig), ("PT corrigido (v6 + E5 A)", nova)]
        fundos = [(255, 255, 255), (40, 40, 48)]
        larg = 420 if nome == "et_icon2" else 370
        folha(sai / f"comparacao/{nome}_textura_1x.png", f"D2 {nome}: textura inteira, 1× (nativa)", itens, (0, 0, larg, 56), 1, fundos)
        folha(sai / f"comparacao/{nome}_textura_3x.png", f"D2 {nome}: textura, ×3 sem suavização", itens, (0, 0, larg, 56), 3, fundos[:1])
        folha(sai / f"comparacao/{nome}_rotulo_minijogo_8x.png", f"D2 {nome}: 1º ícone (minijogo), ×8 sem suavização",
              itens, (0, 0, 56, 56), 8, fundos)
        # PNGs isolados, nativos e ×8 (vizinho mais próximo), para conferência direta
        for rot, a in itens:
            tag = rot.split(" (")[0].replace(" ", "_")
            Image.fromarray(a, "RGBA").save(sai / f"comparacao/{nome}_{tag}_1x.png")
            Image.fromarray(a, "RGBA").resize((a.shape[1] * 8, a.shape[0] * 8), Image.NEAREST).save(sai / f"comparacao/{nome}_{tag}_8x.png")
    for f in tmp.iterdir(): f.unlink()
    tmp.rmdir()
    for r in rel:
        print(f"{r['nome']}: chamada original reproduz a v5 aprovada: {r['rep_v5']}")
        print(f"  candidata {r['cand'].relative_to(ROOT)}  md5 {r['md5']}  sha256 {r['sha']}")
        print(f"  vigente {r['vig'].relative_to(ROOT)}  md5 {r['md5_vig']}")
        print(f"  pixels diferentes da vigente: {r['px']} (x {r['caixa'][0]}–{r['caixa'][2]}, y {r['caixa'][1]}–{r['caixa'][3]}); fora do rótulo do 1º ícone: {r['fora']}")
        print(f"  alfa 0 → RGB {sorted(r['transp'])}; cores {r['cores']} ⊆ paleta vigente: {r['sub']}; codificador A3 P8 idêntico: {r['a3']}")
        for l in r["log"]: print("   ", l)


if __name__ == "__main__":
    main()
