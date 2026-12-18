#!/usr/bin/env python3
"""Créditos do projeto PT-BR (pedido do Mike, 17/11), nos dois discos, nas imagens em que o inglês pôs os créditos dele:
  * first.dat › logo/tt_cesa.gim (512×272, P8): JP = aviso 「ご注意」 (painel claro, título vermelho centralizado, 8 linhas cinza
    alinhadas à esquerda, destaque em vermelho); o EN do D2 trocou por créditos. PT: o MESMO painel e a mesma lógica do JP
    (título centralizado, bloco à esquerda, mesmas cores medidas: cinza 103, vermelho 209,75,45), com o crédito do projeto.
    D1 JP = D2 JP (idênticas) → uma candidata para os dois discos.
  * PIC1.PNG (480×272, fundo do menu do PSP): o EN pôs 3 linhas em itálico no canto superior esquerdo (x 5, y 3–42; verde
    150,201,100 no D1, laranja 234,163,98 no D2). PT: mesma posição, mesmo corpo, mesmo itálico (Liberation Sans Italic =
    clone métrico da Arial), mesma cor por disco.
Fontes: M PLUS Rounded 1c (painel; a gótica arredondada do projeto, a mais próxima da do JP) e Liberation Sans Italic (PIC1).
  build/venv/bin/python creditos.py
"""
import json
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
D = OUT / "dados"
MR = ROOT / "ferramentas/fontes/mplusrounded1c"
SITE = "https://solisfeeld.github.io/oreimo-portable-ptbr/"
TITULO = "Tradução em português brasileiro"
# (texto, vermelho?) por linha; uma linha pode ter trechos: lista de (texto, vermelho)
CORPO = [[("Esta é uma tradução de fã, gratuita e sem fins", False)],
         [("lucrativos, para o português brasileiro, feita", False)],
         [("pelo projeto ", False), ("SolisFeeld", True), (".", False)],
         [("A referência oficial do projeto é o site:", False)],
         [(SITE, True)],
         [("Se recebeu esta tradução por outro meio, confira", False)],
         [("lá a versão oficial. E, se ainda não tem o jogo,", False)],
         [("apoie os criadores comprando o original.", False)]]
CINZA, VERMELHO = (103, 103, 103), (209, 75, 45)
K = 4


def fonte(nome, px):
    return ImageFont.truetype(str(MR / nome), int(round(px * K)))


def escrever(a, linhas, x0, ys_base, f, cor_padrao):
    """desenha a 4× e reduz (cobertura); compõe sobre a (float RGB)"""
    H, W = a.shape[:2]
    for trechos, yb in zip(linhas, ys_base):
        x = x0
        for txt, vermelho in trechos:
            cob = Image.new("L", (W * K, H * K), 0)
            ImageDraw.Draw(cob).text((x * K, yb * K), txt, font=f, anchor="ls", fill=255)
            c = np.array(cob.resize((W, H), Image.BOX)).astype(float)[..., None] / 255
            cor = np.array(VERMELHO if vermelho else cor_padrao, float)
            a[..., :3] = a[..., :3] * (1 - c) + cor * c
            x += f.getlength(txt) / K
    return a


def na_paleta_jp(im, jp):
    a, j = np.array(im).astype(float), np.array(jp)
    pal = np.unique(j.reshape(-1, 4), axis=0).astype(float)
    m = (a.astype(int) != j.astype(int)).any(-1)
    pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
    idx = ((pre(a[m])[:, None] - pre(pal)[None]) ** 2).sum(2).argmin(1)
    out = j.copy(); out[m] = pal[idx].astype(np.uint8)
    return Image.fromarray(out, "RGBA")


def painel():
    jp = Image.open(D / "d1_jp_tt_cesa.png").convert("RGBA")
    a = np.array(jp).astype(float)
    # limpa o texto JP: dentro do painel (x 64–415, y 12–258), cada linha volta à cor de fundo do painel naquela linha
    # (mediana dos pixels claros da linha) — o painel é um degradê vertical suave
    x0, x1, y0, y1 = 64, 416, 12, 259
    for y in range(y0, y1):
        lin = a[y, x0:x1, :3]
        claros = lin[lin.min(-1) > 200]
        a[y, x0:x1, :3] = np.median(claros, 0) if len(claros) else lin.mean(0)
    ft = fonte("MPLUSRounded1c-ExtraBold.ttf", 17.5)
    fb = fonte("MPLUSRounded1c-Medium.ttf", 13.2)
    # título centralizado no painel (centro x = 239,5 como 「ご注意」), base na mesma altura do título JP
    w = ft.getlength(TITULO) / K
    a = escrever(a, [[(TITULO, True)]], (61 + 418) / 2 - w / 2, [39], ft, VERMELHO)
    # corpo: 8 linhas alinhadas à esquerda em x 71, nas bases das linhas JP (passo ≈ 24 px)
    bases = [73, 97, 121, 145, 169, 193, 217, 241]
    larg = [sum(fb.getlength(t) for t, _ in L) / K for L in CORPO]
    assert 71 + max(larg) <= 412, f"linha passa da margem do painel: {max(larg):.0f}"
    a = escrever(a, CORPO, 71, bases, fb, CINZA)
    im = na_paleta_jp(Image.fromarray(np.clip(np.round(a), 0, 255).astype(np.uint8), "RGBA"), jp)
    for d in ("1", "2"):
        (OUT / f"candidatas/d{d}").mkdir(parents=True, exist_ok=True)
        im.save(OUT / f"candidatas/d{d}/first_dat__logo__tt_cesa.gim.png")
    r = np.array(im).astype(int); j = np.array(jp).astype(int)
    fora = (np.abs(r - j).max(-1) > 0); fora[y0:y1, x0:x1] = False
    return dict(titulo=TITULO, corpo=[''.join(t for t, _ in L) for L in CORPO], maior_linha_px=round(max(larg), 1), margem_dir_px=round(412 - 71 - max(larg), 1),
                px_alterados_fora_do_painel=int(fora.sum()), cores=len(np.unique(r.reshape(-1, 4), axis=0)))


def pic1():
    fi = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf", 13 * K)
    linhas = ["Tradução brasileira de fã", "por SolisFeeld", "https://solisfeeld.github.io/", "oreimo-portable-ptbr/"]
    info = {}
    for d, cor in (("1", (150, 201, 100)), ("2", (234, 163, 98))):
        jp = Image.open(ROOT / f"build/extraido/disco{d}_jp/PIC1.PNG").convert("RGB")
        a = np.array(jp.convert("RGBA")).astype(float)
        a = escrever(a, [[(t, False)] for t in linhas], 5, [13, 27.5, 42, 56.5], fi, cor)
        im = Image.fromarray(np.clip(np.round(a), 0, 255).astype(np.uint8), "RGBA").convert("RGB")
        im.save(OUT / f"candidatas/d{d}/PIC1.PNG")
        r = np.array(im).astype(int); j = np.array(jp).astype(int)
        d_ = np.abs(r - j).max(-1) > 0; ys, xs = np.where(d_)
        info[f"d{d}"] = dict(linhas=linhas, cor=cor, caixa_do_texto=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())], tamanho=list(r.shape))
    return info


def main():
    # PIC1 saiu daqui em 18/11: os créditos de PIC1 agora são gerados por pic1_creditos.py (2 linhas, estilo do EN, sem link);
    # pic1() fica só como registro da versão anterior (candidatas/_HISTORICO_PIC1/) e não é mais chamada.
    # 18/11: o tt_cesa agora é gerado por tt_cesa_pt.py (tipografia do EN, altura medida sem diacríticos, grafia Solisfeeld);
    # painel() fica só como registro da versão anterior (candidatas/_HISTORICO_TTCESA/) e NÃO é mais chamada — rodar este
    # script não grava nada.
    print("creditos.py: nada a gerar (tt_cesa → tt_cesa_pt.py; PIC1 → pic1_creditos.py)"); return
    med = dict(tt_cesa=painel())
    json.dump(med, open(OUT / "candidatas/medidas_creditos.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(med, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
