#!/usr/bin/env python3
"""Imagens de interface com texto japonês -> PT-BR, no estilo do original (padrão do CLAUDE.md).

  build/venv/bin/python ferramentas/imagens_texto.py            # -> build/imagens/pt_ui/<nome do GIM>.png
  build/venv/bin/python ferramentas/imagens_texto.py comparar   # JP × PT lado a lado: build/imagens/comparacao/

(build/venv = venv com OpenCV para a reconstrução de fundo; sem ele cai na difusão simples.)
Cada função trata um recurso e registra a DECISÃO DE COMPOSIÇÃO (CLAUDE.md, "Imagens com texto"):
  * peça única — JP + inglês formam um só letreiro → uma composição PT coesa;
  * bilíngue — camadas distintas (ex.: logotipo JP + linha em romaji) → só a camada latina vira PT;
  * só JP — rótulo japonês → PT no mesmo estilo.
Regra de layout: atlas recortados por coordenadas fixas → o texto PT fica dentro do retângulo do item JP.
Registro de QA: traducao/disco1/sistema/imagens_qa.tsv.
"""
import sys
from pathlib import Path

from dataclasses import replace

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import arte_texto as at  # noqa: E402
import ornamentos  # noqa: E402
from arte_texto import Estilo  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
JP = ROOT / "build" / "imagens" / "jp"
OUT = ROOT / "build" / "imagens" / "pt_ui"
CMP = ROOT / "build" / "imagens" / "comparacao"
DEPURAR_ESTRELA = False
BRANCO, PRETO, VERDE = (255, 255, 255, 255), (0, 0, 0, 255), (110, 205, 25, 255)

# arquivo PNG (exportado por imagens.py) de cada GIM tratado aqui
ORIGEM = {
    "sg_title_select.gim.gz": "image_title__image_title__sg_title_select.gim.gz.png",
    "bd_tmenu.gim": "image_block__title__bd_tmenu.gim.png",
    "bd_pmenu.gim": "image_block__game_sharing__bd_pmenu.gim.png",
    "bd_smenu.gim": "image_block__select__bd_smenu.gim.png",
    "bd_mclear.gim": "image_block__game_sharing__bd_mclear.gim.png",
    "bd_mcomp.gim": "image_block__game_sharing__bd_mcomp.gim.png",
    "bd_mlost.gim": "image_block__game_sharing__bd_mlost.gim.png",
    "bd_mstart.gim": "image_block__game_sharing__bd_mstart.gim.png",
    "CUT_PCUT03.gim": "image_cutin__CUT_PCUT03.gim.png",
    "CUT_PCUT04.gim": "image_cutin__CUT_PCUT04.gim.png",
    "CUT_PCUT05.gim": "image_cutin__CUT_PCUT05.gim.png",
    "sg_systex.gim": "image_main__sg_systex.gim.png",
    "fl_info.gim": "image_main__fl_info.gim.png",
    "et_icon.gim.gz": "image_title__image_title__et_icon.gim.gz.png",
    "et_bg.gim.gz": "image_title__image_title__et_bg.gim.gz.png",
    "CG200A.gim": "image_event__CG200A.gim.png",
    "bd_tbg.gim": "image_block__title__bd_tbg.gim.png",
    "bd_thelp01.gim": "image_block__title__bd_thelp01.gim.png",
}
ORIGEM["sg_start.gim.gz"] = "image_title__image_title__sg_start.gim.gz.png"
ORIGEM["sg_auto_skip.gim"] = "image_main__sg_auto_skip.gim.png"
ORIGEM["sg_new.gim"] = "image_main__sg_new.gim.png"
ORIGEM["al_new.gim.gz"] = "image_title__image_title__al_new.gim.gz.png"
ORIGEM.update({f"s2_t00{i}.gim": f"image_main__s2_t00{i}.gim.png" for i in range(1, 8)})
ORIGEM.update({n: f"image_main__{n}.png" for n in ("sg_go.gim", "sg_page.gim", "sg_hint_good.gim", "sg_hint_bad.gim",
                                                    "os_icon.gim")})
# ícones O.R.E. (ferramentas/ornamentos.py): "pasta@NOME" = só a entrada daquela pasta raiz (nomes repetidos)
ORIGEM.update({"image_main@ORN99.gim": "image_main__ORN99.gim.png", "image_main@ORN66.gim": "image_main__ORN66.gim.png"})
for _k in (1, 8, 19, 22, 28, 29, 37):
    ORIGEM[f"image_ornament@ORN{_k:02d}.gim"] = f"image_ornament__ORN{_k:02d}.gim.png"
    ORIGEM[f"image_main@ORN{_k - 1:02d}.gim"] = f"image_main__ORN{_k - 1:02d}.gim.png"
for _k in range(1, 65):                   # 25/10 (decisão final do Mike): "Get!" → "Pegou!" nos 64 cut-ins
    ORIGEM[f"CUT_ORN{_k:02d}.gim"] = f"image_cutin__CUT_ORN{_k:02d}.gim.png"


def jp(nome_gim):
    return Image.open(JP / ORIGEM[nome_gim]).convert("RGBA")


def bbox(a, r):
    x0, y0, x1, y1 = r
    ys, xs = np.where(a[y0:y1, x0:x1, 3] > 20)
    if not len(ys):
        return r
    return (x0 + xs.min(), y0 + ys.min(), x0 + xs.max() + 1, y0 + ys.max() + 1)


def amostra(a, m):
    return tuple(int(v) for v in np.median(a[m][:, :3], 0)) + (255,)


def estrela(W, H, cx, cy, R, ang, ri=0.5):
    pts = []
    for k in range(10):
        rr = R if k % 2 == 0 else R * ri
        t = ang + k * np.pi / 5
        pts.append((cx + rr * np.sin(t), cy - rr * np.cos(t)))
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon(pts, fill=255)
    return np.array(m) > 0


# ================================================================ cut-ins da Conversa a Dois
CUT_TAM, CUT_CY = 38, 63


def cortes_conversa():
    """CUT_PCUT03/04 「ツーショット開始/終了 + Two shot start/end」 e PCUT05 「緊急回避!? + Urgent evasion!?」.
    Composição: PEÇA ÚNICA (o inglês tem o mesmo tratamento e está travado ao japonês — um só letreiro)
    → uma linha PT coesa no mesmo estilo (gradiente amostrado do JP, contorno branco, sombra suave).
    Remoção: só o que é letreiro (preenchimento + contorno branco colado a ele + sombra); a estrela JP
    fica intacta e os buracos dentro dela são reconstruídos (inpaint), fora dela ficam transparentes."""
    out = {}
    # estrela (cx, cy, R, ângulo, raio interno): ajustada à parte visível (build/ajuste_estrela.py, IoU 0,93–0,96)
    for nome, frase, cor_e, x_txt0, geo in (
            ("CUT_PCUT03.gim", "Início da Conversa a Dois", "amarela", 116, (133.657, 60.429, 52.657, -0.25, 0.57)),
            ("CUT_PCUT04.gim", "Fim da Conversa a Dois", "ciano", 116, (133.657, 60.429, 52.657, -0.25, 0.57)),
            # canvas de 256 px: a frase vai em 2 linhas do MESMO estilo e tamanho (um bloco só)
            ("CUT_PCUT05.gim", "Fuga de\nemergência!?", "amarela", 46, (63.343, 61.571, 54.886, -0.25, 0.57))):
        a = np.array(jp(nome))
        H, W = a.shape[:2]
        rgb = a[..., :3].astype(int)
        lum = rgb.mean(2)
        vis = a[..., 3] > 0
        if cor_e == "amarela":
            e = (rgb[..., 0] > 200) & (rgb[..., 1] > 170) & (rgb[..., 2] < 150) & (rgb[..., 1] > rgb[..., 0] - 40)
        else:
            e = (rgb[..., 2] > 200) & (rgb[..., 1] > 170) & (rgb[..., 0] < 190)
        xs = np.arange(W)[None, :]
        regiao = xs >= x_txt0 - 8
        # preenchimento das letras: opaco, não-estrela, não-branco
        letra = (a[..., 3] > 200) & ~e & (lum < 215) & regiao
        if nome == "CUT_PCUT05.gim":     # letras amarelo-oliva: separa da estrela pela vizinhança escura
            letra |= (a[..., 3] > 200) & regiao & (rgb[..., 2] < 60) & (lum < 170)
        letra = letra & at.dilatar_mask(letra, 0)
        perto = at.dilatar_mask(letra, 3)
        txt = (perto & vis & ~(e & ~at.dilatar_mask(letra, 1))) | (letra)
        sombra = vis & (lum < 90) & at.dilatar_mask(letra, 6) & ~e
        txt |= sombra
        ys = np.where(letra.any(1))[0]
        y0, y1 = ys.min(), ys.max()
        Y = np.arange(H)[:, None]
        # perfil do degradê: mediana de cor linha a linha SÓ na palavra JP — de cima até onde a tendência de
        # luminosidade se inverte (abaixo vem a legenda inglesa, com o degradê invertido); reamostrado em 10 paradas.
        # A direção vem do original (PCUT03: laranja→vermelho; PCUT05: oliva escuro→oliva claro).
        cor_l = (a[..., 3] > 200) & (rgb.mean(2) < 225) & ((rgb.max(2) - rgb.min(2)) > 25) & regiao & ~e
        linhas_ok = [y for y in range(y0, y1 + 1) if cor_l[y].sum() >= 12]
        med = [np.median(rgb[y][cor_l[y]], 0) for y in linhas_ok]
        lum_l = [float(m @ (0.3, 0.59, 0.11)) for m in med]
        sentido = np.sign(lum_l[min(6, len(lum_l) - 1)] - lum_l[0]) or 1
        corte = len(lum_l) - 1
        for k in range(4, len(lum_l) - 3):
            if all(sentido * (lum_l[k + j] - lum_l[k]) < -6 for j in (2, 3)):    # inverteu de forma persistente
                corte = k
                break
        perfil = med[:corte + 1]
        idx = np.linspace(0, len(perfil) - 1, 10)
        grad = [tuple(int(v) for v in np.array(perfil)[int(round(i))]) + (255,) for i in idx]
        # estrela: RESTAURADA a partir dos próprios pixels do JP (simetria de 5 pontas; ver estrela_cutin.py).
        # máscara do letreiro JP = letras + contorno branco colado + sombra (tudo que não é a estrela)
        import estrela_cutin
        letreiro = at.dilatar_mask(letra, 5) & regiao & ~(e & ~at.dilatar_mask(letra, 2))
        letreiro |= sombra | (regiao & vis & ~e & (lum > 215) & at.dilatar_mask(letra, 6))
        b, est_m, info = estrela_cutin.restaurar(a, letreiro, cor_e)
        print(nome, "estrela restaurada:", info)
        if DEPURAR_ESTRELA:
            Image.fromarray(b, "RGBA").save(f"/tmp/claude-1000/-home-mike-Documentos-Oreimo/9de4e568-f02f-4fae-ad93-0388f08fb79e/scratchpad/estrela_{nome}.png")
            Image.fromarray((letreiro * 255).astype(np.uint8)).save(f"/tmp/claude-1000/-home-mike-Documentos-Oreimo/9de4e568-f02f-4fae-ad93-0388f08fb79e/scratchpad/letreiro_{nome}.png")
        im = Image.fromarray(b, "RGBA")
        # contorno branco ~3 px e sombra escura suave para baixo/direita, medidos no JP
        est = Estilo(fonte="cond_preto", tam_max=46, grad=grad, contornos=[(3, (247, 247, 247, 255))],
                     sombra=(3, 3, 2.5, (8, 8, 8, 120)), espaco=0.4, entrelinha=0.92)
        print(nome, "degradê:", grad[0][:3], "→", grad[len(grad) // 2][:3], "→", grad[-1][:3])
        meio = (y0 + y1) / 2
        meia = 26 if "\n" not in frase else 40
        # limite à direita: no PPSSPP "Início da Conversa a Doi|s" saiu cortado com o texto até x=506
        # medido na captura: estrela em x_tela ≈ x_textura − 18 → borda da tela (480) ≈ x_textura 498
        x_dir = min(W - 6, 484)
        camada = Image.new("RGBA", im.size, (0, 0, 0, 0))
        if nome in ("CUT_PCUT03.gim", "CUT_PCUT04.gim"):
            # 31/10 (pedido do Mike): como no JP, o texto parte do centro da estrela (palavra JP: x 120, y 46–86, centro 66; antes o PT ficava
            # 14 px abaixo) e com o traço do JP (6 px; a Black dava 8). Mesmo corpo nos dois cut-ins
            at.escrever(camada, (120 - 3, CUT_CY - meia, x_dir, CUT_CY + meia), frase, replace(est, fonte="cond_extra", alinhar="esq"), tam=CUT_TAM)
        else:
            at.escrever(camada, (x_txt0 - 6, int(meio - meia), x_dir, int(meio + meia)), frase, est)
        if nome in ("CUT_PCUT03.gim", "CUT_PCUT04.gim"):
            im = Image.fromarray(_vertice_direito(np.array(im), np.array(camada)[..., 3]), "RGBA")
        im.alpha_composite(camada)
        out[nome] = im
    return out


def _vertice_direito(b, alfa_txt):
    """Vértice côncavo da direita da estrela (PCUT03/04): no JP fica sob o letreiro de 2 linhas; com a linha PT ele
    aparece, e a borda branca restaurada ali saía ondulada/torta (Mike, 23–25/10). Traçado (recorte do Mike, 25/10): a
    aresta de cima desce em RETA até a quina e, depois dela, segue para a DIREITA até o contorno do texto, formando o
    "<" — é a geometria da estrela de 5 pontas: no vértice interno as duas arestas são simétricas em relação à linha
    radial (quase horizontal ali), então à inclinação de cima (≈ −0,5 px/linha) corresponde ≈ +0,4 px/linha embaixo
    (medido no recorte dele: −0,56 e +0,41). Cada linha recebe o perfil de uma linha original da aresta (corpo → borda
    branca → transição → sombra), deslocado até a posição do traçado."""
    sil = b[..., 3] > 128
    borda = {}
    for y in range(30, 75):                       # borda direita contínua a partir de x 140 (dentro da estrela)
        lin = sil[y, 140:215]
        if not lin[0]:
            continue
        fora = np.where(~lin)[0]
        borda[y] = 140 + (fora[0] if len(fora) else lin.size) - 1
    vy = min((y for y in borda if 45 <= y <= 70), key=lambda y: (borda[y], y))   # vértice: 1ª linha da borda mais à esquerda
    # reta de cima ajustada nas linhas ORIGINAIS da aresta (acima da área restaurada) e aplicada até a quina
    acima = [y for y in range(vy - 18, vy - 8) if y in borda]
    k, c = np.polyfit(acima, [borda[y] for y in acima], 1)
    y_mod = vy - 10
    modelo = b[y_mod].copy()
    e0 = k * y_mod + c
    quina = k * vy + c
    out = b.copy()
    x0, x1 = 140, 215
    for y in range(vy - 8, b.shape[0]):
        alvo = (k * y + c) if y < vy else (quina + 0.41 * (y - vy))
        if y >= vy and alfa_txt[y, int(alvo) - 3:int(alvo) + 6].max() > 200:      # chegou ao contorno do texto
            break
        s_ = int(round(e0 - alvo))
        lo, hi = max(x0, x0 - s_), min(x1, x1 - s_)
        out[y, lo:hi] = modelo[lo + s_:hi + s_]
    return out


def tinta_linha(tamanho, fonte, tam, texto, base, x=None, cx=None, espaco=0.0, negrito=0.0, K=8):
    """Máscara de uma linha desenhada a K× e reduzida: letras sem deformação, com espaçamento exato (arredondar a 1× abre buracos).
    negrito = px engrossados em volta do traço (negativo afina)."""
    f = ImageFont.truetype(str(at.FONTES[fonte]), tam * K)
    total = f.getlength(texto) + (len(texto) - 1) * espaco * K
    x0 = x * K if x is not None else cx * K - total / 2
    L = Image.new("L", (tamanho[0] * K, tamanho[1] * K), 0)
    d = ImageDraw.Draw(L)
    for i, c in enumerate(texto):
        d.text((x0 + f.getlength(texto[:i]) + i * espaco * K, base * K), c, font=f, anchor="ls", fill=255)
    a = np.array(L)
    if negrito:
        r = int(round(abs(negrito) * K))
        forma = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
        a = cv2.dilate(a, forma) if negrito > 0 else cv2.erode(a, forma)
    return np.array(Image.fromarray(a).resize(tamanho, Image.BOX))


def perfil_halo(a, nucleo, n=12):
    """Alfa médio do efeito do JP por distância (px) ao núcleo branco das letras."""
    d = cv2.distanceTransform((~nucleo).astype(np.uint8), cv2.DIST_L2, 5)
    return [255.0] + [float(a[..., 3][(d > k - 0.5) & (d <= k + 0.5)].mean()) for k in range(1, n)]


def halo_jp(texto, a, x0, x1):
    """Põe sob o texto branco o brilho do original `a`: mesma curva de alfa por distância e o degradê horizontal dele (a cor vai do tom
    escuro à esquerda ao claro à direita), estendido sobre x0–x1 do texto PT."""
    t = np.array(texto).astype(float)
    nucleo_jp = (a[..., :3].min(2) > 235) & (a[..., 3] > 230)
    curva = perfil_halo(a.astype(float), nucleo_jp)
    d = cv2.distanceTransform((t[..., 3] < 128).astype(np.uint8), cv2.DIST_L2, 5)
    alfa = np.interp(d, range(len(curva)), curva, right=0)
    dist_jp = cv2.distanceTransform((~nucleo_jp).astype(np.uint8), cv2.DIST_L2, 5)
    anel = (dist_jp >= 2) & (dist_jp <= 7) & (a[..., 3] > 60)
    W = a.shape[1]
    # perfil de cor por coluna no JP, suavizado, lido no trecho do texto JP (x 10–247)
    perfil = np.zeros((W, 3))
    for x in range(W):
        z = anel[:, max(0, x - 15):x + 15]
        perfil[x] = a[:, max(0, x - 15):x + 15][z][:, :3].mean(0) if z.any() else np.nan
    cols = np.where(~np.isnan(perfil[:, 0]))[0]
    pos = 10 + (np.arange(W) - x0) / max(x1 - x0, 1) * 237
    halo = np.zeros(t.shape, np.uint8)
    for c in range(3):
        halo[..., c] = np.interp(pos, cols, perfil[cols, c])[None, :].repeat(a.shape[0], 0).astype(np.uint8)
    halo[..., 3] = alfa.astype(np.uint8)
    im = Image.fromarray(halo, "RGBA")
    im.alpha_composite(texto)
    return im


# ================================================================ minigame: missões
MISSAO_TAM, MISSAO_BASES = 38, (41, 79)


def missoes():
    """bd_mclear/mcomp/mlost/mstart 「ミッション成功 + Success!」 etc. PEÇA ÚNICA → uma linha PT.
    Estilo do JP: letras BRANCAS com brilho colorido suave (cor amostrada dos pixels mais saturados do
    brilho original)."""
    out = {}
    for nome, txt in (("bd_mclear.gim", "Missão\nCumprida!"), ("bd_mcomp.gim", "Missão\nCompleta!"),
                      ("bd_mlost.gim", "Missão\nFracassada!"), ("bd_mstart.gim", "Missão\nIniciada!")):
        a = np.array(jp(nome))
        H, W = a.shape[:2]
        # 31/10 (pedidos do Mike): em 2 linhas como o JP/EN, as 4 com a mesma fonte (Anton, a mais próxima do inglês), tamanho e posição;
        # brilho com a curva do JP e o degradê dele, do tom escuro à esquerda ao claro à direita
        l1, l2 = txt.split("\n")
        larg = max(at._fonte("anton", MISSAO_TAM).getlength(t) for t in (l1, l2))
        x0 = (W - larg) / 2
        camada = np.zeros((H, W, 4), np.uint8)
        camada[..., :3] = 255
        camada[..., 3] = np.maximum(tinta_linha((W, H), "anton", MISSAO_TAM, l1, MISSAO_BASES[0], x=x0),
                                    tinta_linha((W, H), "anton", MISSAO_TAM, l2, MISSAO_BASES[1], x=x0))
        out[nome] = na_paleta_jp(nome, halo_jp(Image.fromarray(camada, "RGBA"), a, x0, x0 + larg))
    return out


# ================================================================ tela de título
def tela_titulo():
    """sg_title_select: 「つづきから + Continue」 etc., 4 estados por item (normal, selecionado, selecionado
    verde, desativado). PEÇA ÚNICA (a legenda inglesa tem o mesmo tratamento e está travada ao rótulo) →
    um rótulo PT, gótica arredondada como o JP. Os pincéis pretos do JP ficam (o texto é repintado de preto)."""
    im = jp("sg_title_select.gim.gz")
    a = np.array(im)
    linhas = [(4, 56), (62, 118), (124, 187), (187, 244), (245, 302), (308, 364)]
    cols = [(0, 112), (112, 232), (232, 354), (354, 470)]
    itens = ["Continuar", "Novo jogo", "Instalar", "Extras", "Opções", "Conexão\nde dados"]
    caixas = []
    for li, (ya, yb) in enumerate(linhas):
        for ci, (xa, xb) in enumerate(cols):
            b = bbox(a, (xa, ya, xb, yb))
            if b == (xa, ya, xb, yb):
                continue
            caixas.append((li, ci, b, (xa, ya, xb, yb)))
            sub = a[b[1]:b[3], b[0]:b[2]]
            if ci in (1, 2):
                sub[sub[..., 3] > 0, :3] = 0          # pincel preto: texto repintado de preto
            else:
                sub[:] = 0
    im = Image.fromarray(a, "RGBA")
    # tamanho ÚNICO para todos os rótulos (no JP as palavras têm todas a mesma altura): o maior que cabe
    # em todos os itens; "Conexão de dados" vai em 2 linhas com esse mesmo tamanho
    # rotação de cada rótulo medida no JP (eixo principal dos pixels da palavra JP; igual nos 4 estados)
    ANG = [-2.1, 2.1, 10.9, -4.6, 2.1, 1.0]

    def estilo(ci, li=0):
        f = dict(fonte="arred_preto", tam_max=26, entrelinha=0.87 if li != 5 else 0.78, rotacao=ANG[li])
        # acabamento por estado, medido pixel a pixel no JP (23/10, perfil a partir da borda da letra):
        #  normal     = preenchimento preto + contorno branco nítido ~1,5 px (1 px sólido + borda suavizada),
        #               SEM brilho/sombra (d1 a=253, d2 a=138, d3 a=4)
        #  selecionado = branco sobre o pincel preto;  verde = (141,195,86) sobre o pincel
        #  desativado = preenchimento cinza (192) + o mesmo contorno branco
        if ci == 0:
            return Estilo(cor=PRETO, contornos=[(1, (255, 255, 255, 70)), (1, BRANCO)], **f)
        if ci == 3:
            return Estilo(cor=(192, 192, 192, 255), contornos=[(1, (255, 255, 255, 60)), (1, BRANCO)], **f)
        return Estilo(cor=BRANCO if ci == 1 else (141, 195, 86, 255), **f)

    # o jogo recorta quase a célula inteira (~120×56; ISO diagnóstica testes/visuais/titulo_diag):
    # estados sem pincel usam a célula, centrados no texto JP; com pincel, o interior do pincel
    def ret(ci, b, cel, li=0):
        if li == 5 and ci in (1, 2):     # 2 linhas: altura inteira do pincel (o JP também empilha 2 linhas)
            return (b[0] + 3, b[1], b[2] - 3, b[3])
        if ci in (0, 3):
            cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
            return (int(max(cel[0] + 4, cx - 52)), int(cy - 22), int(min(cel[2] - 4, cx + 52)), int(cy + 22))
        return (b[0] + 3, b[1] + 3, b[2] - 3, b[3] - 3)
    tams = {(li, ci): at.ajustar(itens[li], estilo(ci, li), *(lambda r: (r[2] - r[0], r[3] - r[1]))(ret(ci, b, c, li)))
            for li, ci, b, c in caixas}
    tam = min(tams.values())
    print("título: tamanhos por item", {(itens[li][:8], ci): t for (li, ci), t in tams.items()}, "-> usado", tam)
    for li, ci, b, c in caixas:
        at.escrever(im, ret(ci, b, c, li), itens[li], estilo(ci, li), tam=tam)
    return {"sg_title_select.gim.gz": im}


# ================================================================ minigame: menus e nomes
TAM_NOMES, PESO_NOMES = 22, 0.125
TAM_PMENU, PESO_PMENU, VERDE_EN = 16, 0.25, (103, 216, 20)
AFINAR_DICA = -0.25     # 31/10 (pedido do Mike): BOA!! sem aparência de negrito (aprovado; não mexer)
AFINAR_RUIM = -0.3125   # 31/10 (pedido do Mike): RUIM! no nível visual do BOA!!: −0,25 ficou grosso, −0,5 ficou fino
def menus_bloco():
    """bd_tmenu 「スタート/Start…」 e bd_pmenu 「つづける/Continue…」: PEÇA ÚNICA → um rótulo PT.
    bd_pmenu: estado normal = texto VAZADO num pincel branco (reproduzido); selecionado = verde."""
    out = {}
    for nome, itens, cor_pincel, cor_norm in (
            ("bd_tmenu.gim", ["Iniciar", "Ajuda", "Sair"], (0, 0, 0), BRANCO),
            ("bd_pmenu.gim", ["Continuar", "Personagens", "Título", "Próximo", "Repetir"], (255, 255, 255), None)):
        a = np.array(jp(nome))
        caixas = []
        for li in range(len(itens)):
            ya = [0, 56, 112, 168, 224][li]
            if nome == "bd_pmenu.gim":
                # mesmo pincel nas duas colunas (deslocado 128 px). Coluna esquerda: texto vazado →
                # buracos preenchidos onde a coluna direita é opaca (dentro do fechamento do pincel);
                # a coluna direita recebe o mesmo pincel limpo (as letras verdes que saíam dele somem).
                L = a[ya:ya + 56, 0:128]
                R = a[ya:ya + 56, 128:256]
                vis = L[..., 3] > 128
                fech = np.array(Image.fromarray((vis * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(11))
                                .filter(ImageFilter.MinFilter(11))) > 0
                buraco = fech & (L[..., 3] < 250) & (R[..., 3] > 200)
                L[buraco, 3] = R[buraco, 3]
                L[L[..., 3] > 0, :3] = cor_pincel
                R[:] = L
            for ci, (xa, xb) in enumerate(((0, 128), (128, 256))):
                b = bbox(a, (xa, ya, xb, ya + 56))
                caixas.append((li, ci, b))
                if nome != "bd_pmenu.gim":
                    sub = a[b[1]:b[3], b[0]:b[2]]
                    sub[sub[..., 3] > 0, :3] = cor_pincel
        im = Image.fromarray(a, "RGBA")
        if nome == "bd_pmenu.gim":
            # 31/10 (pedidos do Mike): só o texto muda. Anton, próxima do inglês do JP, maiúsculas de 14 px como ele, engrossada até o peso dele;
            # estado normal vazado no pincel, estado selecionado no verde do inglês. O pincel fica como está
            arr = np.array(im)
            for li, ci, b in caixas:
                # mesma altura relativa nos 5 botões; o centro da coluna é o do pincel, não o da caixa com as letras do JP
                m = tinta_linha(im.size, "anton", TAM_PMENU, itens[li], li * 56 + 33, cx=61.5 + 128 * ci, espaco=-0.1, negrito=PESO_PMENU)
                if ci == 0:
                    arr[..., 3] = (arr[..., 3].astype(int) * (255 - m.astype(int)) // 255).astype(np.uint8)
                else:
                    k = (m / 255.0)[..., None]
                    arr[..., :3] = (arr[..., :3] * (1 - k) + np.array(VERDE_EN) * k).astype(np.uint8)
            out[nome] = Image.fromarray(arr, "RGBA")
            continue

        # rotação de cada rótulo medida no JP (bd_tmenu: スタート +1,2°, ヘルプ +3,9°, やめる −3,0°; bd_pmenu reto)
        rot = [1.2, 3.9, -3.0] if nome == "bd_tmenu.gim" else [0.0] * 5

        def est_de(ci, li=0):
            return Estilo("cond_preto", 30, cor=cor_norm if ci == 0 else VERDE, espaco=0.15, rotacao=rot[li])
        mx = 4 if nome == "bd_pmenu.gim" else 7
        rr = {(li, ci): (b[0] + mx, b[1] + 7, b[2] - mx, b[3] - 7) for li, ci, b in caixas}
        tam = min(at.ajustar(itens[li], est_de(ci, li), r[2] - r[0], r[3] - r[1]) for (li, ci), r in rr.items())
        for li, ci, b in caixas:
            at.escrever(im, rr[(li, ci)], itens[li], est_de(ci, li), tam=tam)
        out[nome] = im
    # nomes das personagens (seleção): mincho colorido como o JP — cor amostrada de cada nome
    a = np.array(jp("bd_smenu.gim"))
    nomes = ["Kirino", "Kuroneko", "Saori", "Manami", "Ayase", "Kanako", "Index", "???"]
    cores = []
    for i in range(8):
        sub = a[i * 24:i * 24 + 24]
        cores.append(amostra(sub, sub[..., 3] > 200))
    im = Image.new("RGBA", (a.shape[1], a.shape[0]), (0, 0, 0, 0))
    # 31/10 (pedidos do Mike): mais perto do caráter dos nomes JP (mincho): P052 Bold, de traço caligráfico, no mesmo corpo em todos os nomes e um
    # pouco mais encorpada; ??? = ？ de largura cheia em mincho, o mesmo desenho do JP, com o espaçamento dele e o mesmo reforço
    at.FONTES.setdefault("p052", Path("/usr/share/fonts/opentype/urw-base35/P052-Bold.otf"))
    for i, (n, c) in enumerate(zip(nomes, cores)):
        if n == "???":
            m = np.zeros((a.shape[0], a.shape[1]), np.uint8)
            for k in (-1, 0, 1):
                m = np.maximum(m, tinta_linha((a.shape[1], a.shape[0]), "mincho", 22, "？", i * 24 + 19, cx=64 + k * 20, negrito=PESO_NOMES))
        else:
            m = tinta_linha((a.shape[1], a.shape[0]), "p052", TAM_NOMES, n, i * 24 + 19, cx=64, negrito=PESO_NOMES)
        camada = np.zeros(a.shape, np.uint8)
        camada[..., :3] = c[:3]
        camada[..., 3] = m
        im.alpha_composite(Image.fromarray(camada, "RGBA"))
    out["bd_smenu.gim"] = im
    return out


# ================================================================ carimbos do Kyousuke
def _distancia(m, n=60):
    d = np.zeros(m.shape, int)
    cur = Image.fromarray((m * 255).astype(np.uint8))
    for k in range(1, n + 1):
        arr = np.array(cur) > 0
        d[arr] = k
        cur = cur.filter(ImageFilter.MinFilter(3))
    return d


def carimbos_kyousuke():
    """s2_t001–007: balão amarelo com 「京介」 + exclamação. SÓ JP → PT no mesmo estilo: letreiro
    arredondado pesado, inclinado, gradiente amarelo→laranja, contorno marrom e brilho claro (amostrados).
    Interior do balão refeito pelo perfil de cor do próprio balão em função da distância à borda."""
    out = {}
    # 27/10: traduções da entrega mantidas por decisão do Mike (a proposta "Pra mim!?"/"Pura verdade" foi recusada)
    pal = ["Nem pensar!!", "Hã!?", "Joga fora", "O quê?", "Eu!?", "Idiota!!", "É verdade!"]
    for i, p in enumerate(pal, 1):
        nome = f"s2_t00{i}.gim"
        a = np.array(jp(nome))
        rgb = a[..., :3].astype(int)
        forma = a[..., 3] > 250
        dist = _distancia(forma)
        escuro = (rgb.mean(2) < 200) | ((rgb[..., 2] < 60) & (rgb[..., 1] < 170))
        # o letreiro JP tem uma borda externa amarelo-clara além do contorno marrom: dilatação maior
        txt = at.dilatar_mask(escuro & (dist > 6), 7) & (dist > 4)
        # perto da borda do balão: só os pixels com cor de letreiro (laranja/marrom, G < 215), não o amarelo da borda
        cor_letra = (rgb[..., 0] > 150) & (rgb[..., 1] < 215) & (rgb[..., 2] < 90) | (rgb.mean(2) < 150)
        txt |= cor_letra & at.dilatar_mask(escuro & (dist > 6), 12) & (dist > 0) & forma
        rot = np.zeros_like(txt)
        rot[0:48, 0:100] = True
        amarelo = (rgb[..., 0] > 220) & (rgb[..., 1] > 190) & (rgb[..., 2] < 170)
        contorno_rot = rot & (rgb.mean(2) < 150) & (a[..., 3] > 100)      # contorno marrom de 「京介」
        fech = Image.fromarray((at.dilatar_mask(contorno_rot, 1) * 255).astype(np.uint8))
        fech = np.array(fech.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.MinFilter(5))) > 0
        lixo = at.dilatar_mask((rot & ~amarelo & ~(rgb.mean(2) > 225) & (a[..., 3] > 0)) | (fech & rot), 2)
        txt |= lixo & (dist > 0)
        # cores do letreiro original (para o PT)
        letra = escuro & (dist > 8) & (a[..., 3] > 250)
        cont = amostra(a, letra & (rgb.mean(2) < 120))
        perfil, ult = {}, None
        for k in range(1, dist.max() + 1):
            sel = (dist == k) & ~txt & forma
            if sel.any():
                perfil[k] = np.median(a[sel], 0)
        for k in range(1, dist.max() + 1):
            if k in perfil:
                ult = perfil[k]
            elif ult is not None:
                perfil[k] = ult
        b = a.copy()
        b[lixo & (dist == 0)] = 0
        brilho_velho = at.dilatar_mask(fech, 5) & rot & (a[..., 3] < 250) & (dist == 0)
        b[brilho_velho] = 0
        ys, xs = np.where(txt)
        for y, x in zip(ys, xs):
            if dist[y, x] in perfil:
                b[y, x] = perfil[dist[y, x]]
        # 27/10 (Mike: "remendo perto do nome"): a área de 「京介」 (letras + 6 px) é refeita por inpainting de cor E
        # transparência a partir do balão ao redor — antes ficavam lascas amarelas do JP acima do nome, um furo
        # transparente dentro do balão e a borda superior "reta" no oval. O JP não tem brilho fora do balão (alfa cai
        # a 0 a 1 px do contorno marrom; medido), então o nome PT também não leva brilho.
        import cv2
        forma_oval = i in (3, 4, 7)                    # 捨ててくれ / なに? / 絶対本当: balão oval (os outros, espinhos)
        letras_rot = ((rgb.mean(2) < 150) | ((rgb[..., 0] > 200) & (rgb[..., 2] < 90) & (rgb[..., 1] < 215))) & \
            (a[..., 3] > 100)
        letras_rot[48:] = False
        letras_rot[:, 100:] = False
        R = cv2.dilate(letras_rot.astype(np.uint8), np.ones((13, 13), np.uint8))
        R[52:] = 0
        # o balão é simétrico na horizontal (oval: erro 0,000 no alfa fora do nome; espinhos: 0,04) -> a área do nome
        # recebe o ESPELHO do lado direito (borda e degradê reais, não um "calombo"); só onde o espelho também cai
        # no nome entra o inpainting
        eixo2 = 255 if forma_oval else 261          # eixo = 127,5 (oval) / 130,5 (espinhos), medidos no JP
        Rm = R > 0
        ys_r2, xs_r2 = np.where(Rm)
        xm = eixo2 - xs_r2
        ok = (xm >= 0) & (xm < b.shape[1])
        ok[ok] &= ~Rm[ys_r2[ok], xm[ok]]
        b[ys_r2[ok], xs_r2[ok]] = b[ys_r2[ok], xm[ok]]
        if not forma_oval:
            # 27/10 (Mike: pontas retas "/\", nada de "/("): nos balões de espinhos (silhueta idêntica nos 4) a área do
            # nome é refeita pela GEOMETRIA do JP — retas ajustadas (subpixel, pelo alfa) às bordas que o JP mostra:
            # ponta inferior esquerda (4; 48,5) com lado de baixo até (22; 63) e de cima y = 49,07 − 0,252x; o espinho
            # escondido sob 「京介」 tem a ponta em (75,4; 8,7) — a mesma que aparece ao lado de 「介」 — com o lado
            # esquerdo y = 9,84 − 2,48(x − 75) até o vale (65,9; 32,5) e o direito y = 0,4636x − 26,23 até o vale
            # (110,1; 24,8). Alfa por superamostragem 4×4; cor pelo perfil do próprio balão (distância à nova borda).
            def _topo(x):
                return np.where(x < 65.9, 49.07 - 0.252 * x,
                                np.where(x < 75.4, 9.84 - 2.48 * (x - 75), 0.4636 * x - 26.23))
            ys_r2, xs_r2 = np.where(Rm)
            sub = (np.arange(4) + 0.5) / 4
            sx = xs_r2[:, None, None] + sub[None, :, None]
            sy = ys_r2[:, None, None] + sub[None, None, :]
            dentro = (sx >= 4) & (sy > _topo(sx)) & (sy < 48.5 + 0.83 * (sx - 4))
            alf_novo = (dentro.mean((1, 2)) * 255).round().astype(np.uint8)
            b[ys_r2, xs_r2, 3] = alf_novo
            forma_nova = b[..., 3] > 250
            dist_nova = _distancia(forma_nova)
            for y, x in zip(ys_r2, xs_r2):
                d_ = max(1, int(dist_nova[y, x]))
                if d_ in perfil:
                    b[y, x, :3] = perfil[d_][:3]
            ok = np.ones(len(ys_r2), bool)                 # nada sobra para o inpainting
        resto = np.zeros_like(Rm)
        resto[ys_r2[~ok], xs_r2[~ok]] = True
        if resto.any():
            borda = (dist >= 1) & (dist <= 3) & ~Rm
            cor_borda = np.median(b[borda][:, :3], 0).astype(np.uint8) if borda.any() else np.array([255, 220, 60], np.uint8)
            rgb_b = b[..., :3].copy()
            rgb_b[b[..., 3] < 60] = cor_borda           # sem preto sob o transparente (vazaria no inpainting)
            r8 = resto.astype(np.uint8)
            rgb_b = cv2.inpaint(rgb_b, r8, 6, cv2.INPAINT_TELEA)
            alf = np.clip((cv2.inpaint(b[..., 3].copy(), r8, 6, cv2.INPAINT_TELEA).astype(float) - 128) * 2.2 + 128, 0, 255)
            b[resto, :3] = rgb_b[resto]
            b[resto, 3] = alf[resto].astype(np.uint8)
        im = Image.fromarray(b, "RGBA")
        # degradê das letras amostrado no próprio carimbo JP (palavra grande, linhas abaixo do rótulo):
        # (255,209,29) → (255,174,2); o rótulo 「京介」 usa o mesmo perfil
        # 27/10 (Mike): letreiro no estilo do JP — M+ Rounded ExtraBold (a Black era grossa demais), degradê amostrado
        # linha a linha no preenchimento das letras JP (o filtro antigo G < 215 descartava o amarelo-limão do topo),
        # contorno marrom 2 px + sombra marrom (1, 1) (no JP o marrom é mais grosso embaixo/à direita) — mas com o
        # MESMO tamanho aparente e a MESMA centralização da versão entregue: para cada texto, o tamanho é o que iguala a
        # altura da tinta (letras + contorno) do letreiro antigo, na mesma caixa centralizada
        perto_letra = at.dilatar_mask(escuro & (dist > 6), 4)
        ml = (a[..., 3] > 250) & (rgb[..., 0] > 200) & (rgb[..., 2] < 130) & (rgb[..., 1] < 240) & perto_letra & (dist > 5)
        ml[:38] = False
        lin = [y for y in range(38, 110) if ml[y].sum() >= 6]
        grad = ((255, 209, 29, 255), (255, 174, 2, 255))
        if len(lin) >= 6:
            ya, yb = lin[0], lin[-1]
            grad = []
            for q in np.linspace(0.08, 0.95, 9):
                y = int(round(ya + q * (yb - ya)))
                sel = ml[max(ya, y - 1):y + 2]
                px = a[max(ya, y - 1):y + 2][sel][:, :3]
                grad.append(tuple(int(v) for v in np.median(px, 0)) + (255,))

        def mesmo_tamanho(texto, antigo, novo, larg_max, desconto):
            """Tamanho do estilo novo cuja tinta MARROM (letras + contorno marrom + sombra) tem a altura da do estilo
            antigo; desconto = o que a medida antiga tem a mais (anel amarelo-claro externo, quase invisível no balão)
            menos a sombra de 1 px do novo."""
            t_ant = antigo.tam_max if antigo.tam_max == antigo.tam_min else at.ajustar(texto, antigo, larg_max, 999)
            h_ant = at.medir(texto, antigo, t_ant)[1] - desconto
            melhor = None
            for t in range(max(8, t_ant - 6), t_ant + 25):
                w, h = at.medir(texto, novo, t)
                if w > larg_max:
                    break
                if melhor is None or abs(h - h_ant) < abs(melhor[1] - h_ant):
                    melhor = (t, h)
            return melhor[0] if melhor else t_ant

        ys_r, xs_r = np.where(contorno_rot)
        caixa_rot = (max(4, xs_r.min() - 6), ys_r.min(), xs_r.max() + 40, ys_r.max() + 2)
        rot_ant = Estilo("arred_preto", 24, grad=grad, contornos=[(1, (255, 238, 120, 255)), (2, cont)],
                         inclinacao=0.12, alinhar="esq")
        t_rot_ant = at.ajustar("Kyousuke", rot_ant, caixa_rot[2] - caixa_rot[0], caixa_rot[3] - caixa_rot[1])
        rot_ant = Estilo("arred_preto", t_rot_ant, tam_min=t_rot_ant, grad=grad,
                         contornos=[(1, (255, 238, 120, 255)), (2, cont)], inclinacao=0.12, alinhar="esq")
        est_rot = Estilo("arred_extra", 24, grad=grad, contornos=[(2, cont)], sombra=(1, 1, 0, cont),
                         inclinacao=0.12, alinhar="esq")
        t_rot = mesmo_tamanho("Kyousuke", rot_ant, est_rot, caixa_rot[2] - caixa_rot[0] + 6, 0)   # medido: sem desconto
        at.escrever(im, caixa_rot, "Kyousuke", est_rot, tam=t_rot)
        caixa = (24, 30, 238, 96)                       # a mesma caixa (e o mesmo centro) da versão entregue
        ant = Estilo("arred_preto", 46, grad=grad, contornos=[(2, (255, 238, 120, 255)), (3, cont)], inclinacao=0.16)
        t_ant = at.ajustar(p, ant, caixa[2] - caixa[0], caixa[3] - caixa[1])
        ant = Estilo("arred_preto", t_ant, tam_min=t_ant, grad=grad,
                     contornos=[(2, (255, 238, 120, 255)), (3, cont)], inclinacao=0.16)
        est = Estilo("arred_extra", 46, grad=grad, contornos=[(2, cont)], sombra=(1, 1, 0, cont), inclinacao=0.16)
        t = mesmo_tamanho(p, ant, est, caixa[2] - caixa[0], 2 * 2 + 1)

        def centro_tinta(estilo, tam, cx=caixa):
            # centro da tinta MARROM (letras + contorno) da frase desenhada numa cópia (só os pixels que a frase muda)
            tmp = im.copy()
            at.escrever(tmp, cx, p, estilo, tam=tam)
            d = np.array(tmp).astype(int)
            mud = np.abs(d - np.array(im).astype(int)).sum(-1) > 0
            marrom = mud & (d[..., :3].mean(2) < 140) & (d[..., 0] > d[..., 1]) & (d[..., 1] >= d[..., 2])
            ys_c, xs_c = np.where(marrom)
            return (xs_c.min() + xs_c.max()) / 2, (ys_c.min() + ys_c.max()) / 2

        # centralização: a frase nova fica com o centro da tinta no MESMO ponto da frase entregue (medido, por balão)
        (ox, oy), (nx, ny) = centro_tinta(ant, t_ant), centro_tinta(est, t)
        dx, dy = int(round(ox - nx)), int(round(oy - ny))
        at.escrever(im, (caixa[0] + dx, caixa[1] + dy, caixa[2] + dx, caixa[3] + dy), p, est, tam=t)
        out[nome] = im
    return out


# ================================================================ diversos
def na_paleta_jp(nome, im):
    """Só os pixels editados vão para a cor mais próxima da paleta JP; o resto fica idêntico ao JP. Com isso a imagem tem até 256
    cores e entra sem reconversão, que alterava a arte inteira (et_bg: 111.967 pixels; 31/10)."""
    j = np.array(jp(nome))
    a = np.array(im).copy()
    pal = np.unique(j.reshape(-1, 4), axis=0).astype(int)
    dif = (a != j).any(2)
    # distância com a cor pesada pelo alfa: um pixel transparente tem de virar transparente, qualquer que seja o RGB guardado nele
    pre = lambda c: np.concatenate([c[..., :3] * c[..., 3:] / 255, c[..., 3:]], -1)
    px, pl = pre(a[dif].astype(float)), pre(pal.astype(float))
    a[dif] = pal[((px[:, None, :] - pl[None, :, :]) ** 2).sum(2).argmin(1)]
    return Image.fromarray(a, "RGBA")


TAM_AVISOS, ESPACO_AVISOS, PESO_AVISOS = 13, 0.55, -0.1875     # Anton: letras de 11 px e largura de オートセーブ (x 5–71, JP 4–72); traço afinado para a borda aparecer, como no JP
CELULAS_AVISOS = ((0, 18), (18, 36), (36, 56))     # cada aviso tem sua célula no atlas; a linha dentro dela define a cor da borda
ET_CENTROS = (18.5, 71.5, 127.5, 180.5, 237.5)     # centro de cada bloco amarelo dos Extras, em x do atlas (x na tela − 112)


def diversos():
    out = {}
    # avisos: 31/10 (pedido do Mike): o contorno do JP são 2 medidas independentes. COR: só depende da linha da célula (degradê vertical
    # 218,16,31 → 0,0,0, igual em borda e halo; o "vermelho em cima, preto embaixo" vem daí, não da direção). FORMA: letra dilatada por um
    # elemento deslocado para baixo e à direita, medido no JP: alfa que cada deslocamento tem em (quase) toda letra (percentil 7, o de menor
    # erro: aplicado às próprias letras JP, erra 22/255 de alfa e 91% do sólido bate). Letras: claro por linha, rosado no topo
    a = np.array(jp("sg_systex.gim"))
    jpf = a.astype(float)
    H, W = a.shape[:2]
    rel = np.zeros(H, int)
    for ya, yb in CELULAS_AVISOS:
        rel[ya:yb] = np.arange(yb - ya)
    cor_borda, cor_letra = np.zeros((20, 3)), np.full((20, 3), 255.0)
    for r in range(20):
        m = (rel[:, None] == r) & (jpf[..., 3] >= 100) & (jpf[..., 1] < 22)
        cor_borda[r] = np.median(jpf[m][:, :3], 0) if m.any() else np.nan
        m = (rel[:, None] == r) & (jpf[..., 3] > 200) & (jpf[..., 1] > 120)
        if m.any():
            cor_letra[r] = np.percentile(jpf[m][:, :3], 90, axis=0)
    ok = ~np.isnan(cor_borda[:, 0])
    cor_borda = np.stack([np.interp(np.arange(20), np.where(ok)[0], cor_borda[ok, c]) for c in range(3)], 1)
    fundo_g = cor_borda[rel, 1][:, None]
    letra_jp = np.clip((jpf[..., 1] - fundo_g) / (255 - fundo_g), 0, 1) * (jpf[..., 3] > 200) > 0.45
    R = 8
    ys, xs = np.where(letra_jp)
    alfa_jp = np.pad(jpf[..., 3], R)
    elemento = {(ox, oy): np.percentile(alfa_jp[ys + R + oy, xs + R + ox], 7) for oy in range(-R, R + 1) for ox in range(-R, R + 1)}
    tinta = np.zeros((H, W), np.uint8)
    for base, t in zip((14, 32, 50), ["Autossalvar", "Pular", "Auto"]):
        tinta = np.maximum(tinta, tinta_linha((W, H), "anton", TAM_AVISOS, t, base, x=5, espaco=ESPACO_AVISOS, negrito=PESO_AVISOS, K=16))
    alfa = np.zeros((H, W))
    for ya, yb in CELULAS_AVISOS:                                    # cada aviso é recortado do atlas: a borda não invade a célula vizinha
        cel = np.pad(tinta[ya:yb] > 115, R)
        for (ox, oy), v in elemento.items():
            if v > 0:
                alfa[ya:yb] = np.maximum(alfa[ya:yb], np.roll(cel, (oy, ox), (0, 1))[R:-R, R:-R] * v)
    k = np.clip((tinta.astype(float) - 40) / 170, 0, 1)[..., None]
    rgb = cor_borda[rel][:, None, :] * (1 - k) + cor_letra[rel][:, None, :] * k
    im = Image.fromarray(np.dstack([rgb, np.maximum(alfa, k[..., 0] * 255)]).astype(np.uint8), "RGBA")
    out["sg_systex.gim"] = na_paleta_jp("sg_systex.gim", im)
    # painel do fluxograma 「インフォメーション」 → "Informações" (verde, mesma altura)
    a = np.array(jp("fl_info.gim"))
    rgb = a[..., :3].astype(int)
    # fundo do painel é uniforme (branco, alfa 128): o texto verde (com antialias claro) volta a ser fundo
    verde = ((rgb[..., 1] - rgb[..., 0]) > 12) | ((rgb[..., 1] - rgb[..., 2]) > 12)
    m = np.zeros(verde.shape, bool)
    m[3:21, 5:170] = True
    a[verde & m] = a[30, 100]
    im = Image.fromarray(a, "RGBA")
    # "Informações" na faixa do cabeçalho (entre as linhas pontilhadas y=3 e y=22), alinhado à esquerda como o JP:
    # início em x=10, maiúsculas de y 7 a 16 (base em 17, como インフォメーション 7–17); arredondada Bold, espaçada
    from PIL import ImageFont as _IF
    fonte_inf = _IF.truetype(str(at.FONTES["arred_preto"]), 14)
    d = ImageDraw.Draw(im)
    x = 10.0
    for c in "Informações":                       # espaçamento entre letras ~1,6 px, como o JP (x 10–113)
        d.text((x, 17), c, font=fonte_inf, anchor="ls", fill=(89, 214, 0, 255))
        x += fonte_inf.getlength(c) + 0.9
    out["fl_info.gim"] = im
    # o mesmo painel existe em 4 cópias idênticas no JP (image_main e image_title, fl_info e fl_info2); a do
    # image_title é a usada no Fluxograma dos Extras (lá ainda aparecia o "Information" do EN)
    for alias in ("fl_info2.gim", "fl_info.gim.gz", "fl_info2.gim.gz"):
        out[alias] = im
    # ícones dos extras: rótulos laranja sob cada ícone
    a = np.array(jp("et_icon.gim.gz"))
    cor = amostra(a, (a[..., 3] > 200) & (np.arange(a.shape[0])[:, None] >= 33))
    a[32:44, :] = 0
    im = Image.fromarray(a, "RGBA")
    # rótulos finos como o JP (traço ~1 px): M PLUS Rounded Medium, maiúsculas, base na linha 40, cor (129,81,29) amostrada.
    # 31/10 (pedido do Mike): a faixa é UMA textura desenhada em x+112; cada rótulo é centrado pela tinta no centro do seu bloco
    # amarelo, medido no PPSSPP (bordas externas 102–159, 155–212, 211–268, 264–321, 321–378). 7,25 px é o maior tamanho comum em
    # que FLUXOGRAMA (46 px) não toca a borda do bloco de CENAS (x 268 na tela) nem a de LISTA O.R.E.; 7,5 px já encosta.
    # Desenhado a 8× e reduzido: a 7,25 px direto, o arredondamento das posições abria buracos entre letras ("MÚSIC AS").
    from PIL import ImageFont as _IF
    K = 8
    fonte_rot = _IF.truetype(str(at.FONTES["arred_medio"]), 7.25 * K)
    tinta = Image.new("L", (im.width * K, 48 * K), 0)
    for cx, t in zip(ET_CENTROS, ["ÁLBUM", "MÚSICAS", "CENAS", "FLUXOGRAMA", "LISTA O.R.E."]):
        rascunho = Image.new("L", (int(fonte_rot.getlength(t)) + 8 * K, 16 * K), 0)
        ImageDraw.Draw(rascunho).text((2 * K, 12 * K), t, font=fonte_rot, anchor="ls", fill=255)
        x0, _y0, x1, _y1 = rascunho.getbbox()
        tinta.paste(rascunho.crop((x0, 0, x1, 16 * K)), (int(round((cx + 0.5) * K - (x1 - x0) / 2)), 28 * K))
    alfa = (np.array(tinta.resize(im.size, Image.BOX)) / 255.0) ** 0.8        # reforço leve: mantém o peso do traço do JP
    a = np.array(im)
    novo = alfa > 0
    a[novo] = (*cor[:3], 255)
    a[novo, 3] = (alfa[novo] * 255).astype(np.uint8)
    im = Image.fromarray(a, "RGBA")
    out["et_icon.gim.gz"] = na_paleta_jp("et_icon.gim.gz", im)
    # título da janela dos extras 「俺の妹が…続くわけがない_おまけ」: o nome do jogo é nome próprio (fica em
    # japonês, como no logotipo); só 「おまけ」 vira "Extras", no mesmo estilo e tamanho
    a = np.array(jp("et_bg.gim.gz"))
    reg = np.zeros(a.shape[:2], bool)
    reg[162:175, 342:372] = True
    escuro = a[..., :3].astype(int).mean(2) < 200
    a = at.remover(a, at.dilatar_mask(escuro & reg, 1), raio=3)
    im = Image.fromarray(a, "RGBA")
    at.escrever(im, (342, 163, 390, 174), "_Extras", Estilo("gotica_reg", 11, tam_min=8, cor=(126, 107, 113, 255),
                                                         contornos=[(0, (0, 0, 0, 0))], alinhar="esq"))
    out["et_bg.gim.gz"] = na_paleta_jp("et_bg.gim.gz", im)
    # aviso de ficção (CG200A): verde arredondado Black, sem contorno, sobre a marca d'água
    a = np.array(jp("CG200A.gim"))
    rgb = a[..., :3].astype(int)
    verde = ((rgb[..., 1] - rgb[..., 0]) > 40) & ((rgb[..., 1] - rgb[..., 2]) > 60)
    cor = amostra(a, verde & (a[..., 3] > 250) & (rgb[..., 1] > 190))
    a = at.remover(a, at.dilatar_mask(verde, 3), raio=7)
    im = Image.fromarray(a, "RGBA")
    linhas = ["Esta história é uma obra de ficção e não tem",
              "nenhuma relação com pessoas, organizações",
              "ou quaisquer outros nomes reais."]
    # 23/10 (Mike): medido no JP — gótica ARREDONDADA (丸ゴシック), linhas de 22 px com passo de 42 (y 83/125/167),
    # larguras 328/405/213 centradas em x 239, verde (139,213,38), sem contorno nem halo (o fundo é branco). A 1ª versão
    # usava gótica quadrada, linhas de 426–437 px (quase borda a borda) e passo 40. Agora: M PLUS Rounded Bold, o
    # maior corpo em que a linha mais larga cabe em ~420 px (JP 405; margem ~30 px contra 37), cada linha centrada em x 239 com a base na mesma
    # faixa das linhas JP (descendentes p/ç/g abaixo, como num texto latino).
    # 23/10 (Mike, rodada final: peso/negrito da FONTE, sem contorno): traço medido no JP ~4 px; a ExtraBold dava ~2 px
    # → M PLUS Rounded BLACK (traço ~4 px), mesmo corpo 18; testados: engrossar a Black (empasta) e redistribuir as
    # linhas como o JP (curta-longa-curta: o corpo cai para 14–15, pequeno demais) — descartados.
    fonte_av = "arred_preto"
    for tam in range(30, 12, -1):
        mms = [ornamentos.letreiro(512, 64, t, fonte_av, tam, cor=cor)[1] for t in linhas]
        largs = [np.ptp(np.where((m_ > 0.5).any(0))[0]) + 1 for m_ in mms]
        if max(largs) <= 420:           # 405 no JP; as linhas PT têm ~44 caracteres contra ~18: margem ~30 px
            break
    print("aviso de ficção: corpo", tam, "larguras", largs)
    for k, t in enumerate(linhas):
        cam, mm = ornamentos.letreiro(512, 64, t, fonte_av, tam, cor=cor)
        # base: a das maiúsculas na mesma altura da linha JP (topo y 83+42k); descendentes ficam abaixo
        ys_ = np.where((mm > 0.5).any(1))[0]
        ornamentos.colocar_letreiro(im, cam, mm, 239, 83 + 42 * k + (ys_.max() - ys_.min()))
    out["CG200A.gim"] = im
    # minigame: logotipo 「着せ替えブロック崩し」 fica; BILÍNGUE: só a linha em romaji vira PT
    a = np.array(jp("bd_tbg.gim"))
    sub = a[94:108, 216:338]
    verde = (sub[..., 1].astype(int) - sub[..., 0]) > 40
    sub[verde] = a[100, 450]
    im = Image.fromarray(a, "RGBA")
    at.escrever(im, (216, 94, 350, 108), "■quebra-blocos troca-roupa",
                Estilo("arred_negrito", 11, tam_min=7, cor=VERDE, alinhar="esq"))
    out["bd_tbg.gim"] = im
    return out


def ajuda_bloco():
    """bd_thelp01: texto de ajuda (gótica regular branca no JP) → PT, mesmas linhas e alinhamento."""
    a = np.array(jp("bd_thelp01.gim"))
    fundo = a[5, 5].copy()
    a[12:62, 150:480] = fundo
    a[66:262, 150:480] = fundo
    im = Image.fromarray(a, "RGBA")
    cor = (235, 235, 235, 255)
    est = Estilo("gotica_reg", 15, cor=cor, alinhar="esq")
    ctl = [("Direcionais", "Mover a raquete"), ("Botão ○", "Lançar a bola"), ("Botão START", "Pausar o jogo")]
    itens = ["Ganha uma raquete extra!", "A bola atravessa os blocos!", "A raquete fica mais comprida!",
             "A raquete fica mais rápida!?", "A bola gruda na raquete!", "A bola se divide!",
             "A bola fica mais rápida!?", "Uma barreira impede a bola de cair 3 vezes!"]
    # tamanho único para todo o texto (como no JP), limitado pela linha mais larga de cada coluna
    tam = min([at.ajustar(c1, est, 86, 17) for c1, _ in ctl] + [at.ajustar(c2, est, 222, 17) for _, c2 in ctl]
              + [at.ajustar(t, est, 318, 22) for t in itens])
    for k, (c1, c2) in enumerate(ctl):
        at.escrever(im, (160, 14 + k * 16, 246, 31 + k * 16), c1, est, tam=tam)
        at.escrever(im, (248, 14 + k * 16, 470, 31 + k * 16), c2, est, tam=tam)
    for k, t in enumerate(itens):
        at.escrever(im, (160, 70 + k * 24, 478, 92 + k * 24), t, est, tam=tam)
    return {"bd_thelp01.gim": im}


def tela_push_start():
    """sg_start 「■push start button」 (tela de título antes do menu; o próprio JP usa inglês, em minúsculas, fonte
    geométrica fina, preta, inclinada ~16°, sem contorno nem sombra). PT: "■pressione start" — mesma função,
    mesmo estilo (minúsculas, geométrica fina = URW Gothic Book), mesmo ângulo e quadradinho."""
    a = np.array(jp("sg_start.gim.gz"))
    H, W = a.shape[:2]
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # quadradinho: o mesmo do original — só o bloco x 0–10, y 30–39 (medido; à direita já começa o "p")
    q = np.zeros_like(a)
    q[29:40, 0:11] = a[29:40, 0:11]
    im.alpha_composite(Image.fromarray(q, "RGBA"))
    # texto: da direita do quadradinho até a borda, base subindo ~16° como no original (Demi = traço ~2 px)
    est = Estilo("geometrica_demi", 30, cor=PRETO, rotacao=15.9, espaco=0.3, alinhar="esq")
    at.escrever(im, (12, 0, W - 2, H), "pressione start", est)
    return {"sg_start.gim.gz": im}


def indicadores():
    """sg_auto_skip: aba verde da caixa de diálogo 「■skip mode / ■auto mode / ■skip & auto」 (inglês no próprio JP;
    instrução ao jogador) → "■modo pular / ■modo auto / ■pular e auto" (coerente com "Pular"/"Auto" do resto da
    interface). Fundo da aba: verde liso com alfa por linha → cada linha refeita com o pixel de fundo da mesma
    linha; ■ original mantido; texto amarelo (255,255,0) na geométrica do original.
    sg_new: etiqueta vermelha "NEW" → "NOVO" (mesma cor, mesma altura)."""
    out = {}
    a = np.array(jp("sg_auto_skip.gim"))
    rgb = a[..., :3].astype(int)
    # texto amarelo + suavização — SEM o branco da borda superior da aba (b alto): a 1ª versão apagava a borda nas
    # linhas 0/18/36 (x 37–106), apontado pelo Mike na aba "modo auto" (23/10)
    amarelo = (rgb[..., 0] > rgb[..., 1] - 40) & (rgb[..., 0] > 110) & (a[..., 3] > 0) & (rgb[..., 2] < 170)
    amarelo[:, :37] = False                                                          # mantém o ■
    from collections import Counter
    for y in range(a.shape[0]):
        dentro = a[y, 37:106, 3] > 0
        if not amarelo[y].any() or not dentro.any():
            continue
        # a aba é verde liso: a cor mais frequente da linha (pixels não amarelos) é o fundo exato daquela linha
        cands = [tuple(v) for v, m in zip(a[y, 37:106], ~amarelo[y, 37:106] & dentro) if m]
        cor = Counter(cands).most_common(1)[0][0] if cands else tuple(a[y, 20])
        a[y, 37:106][dentro] = cor
    im = Image.fromarray(a, "RGBA")
    # medidas do original: texto x 31–95, altura útil ~13 px por faixa, traço fino (Book)
    est = Estilo("geometrica_demi", 13, tam_min=8, cor=(255, 255, 0, 255), alinhar="esq", espaco=0.3)  # Book quebra em tamanho pequeno no Pillow
    for k, t in enumerate(["modo pular", "modo auto", "pular e auto"]):
        at.escrever(im, (38, k * 18 + 3, 104, k * 18 + 17), t, est)
    out["sg_auto_skip.gim"] = im
    # "NEW" do original é fonte de pixels desenhada à mão: 6 px de altura (linhas 5–10), traço de 1 px, verticais
    # sólidas e diagonais suavizadas. "NOVO" no mesmo grade: o N é copiado do original; O e V desenhados no mesmo
    # estilo (cantos/diagonais com alfa ~110, como o W). Nada de fonte vetorial espremida (ficava com 5 px e borrada).
    # 23/10 (Mike): na Lista O.R.E. o "NOVO" encostava no "No." — o JP deixa ~5 px de vão (NEW = x 0–17). Letras de
    # 4 px (mesma grade de 6 px de altura, traço de 1 px, diagonais/cantos suavizados como no NEW) → NOVO em x 0–18.
    n = np.array(jp("sg_new.gim"))
    a2 = np.zeros_like(n)
    S, M = 255, 110
    N = [[S, 0, 0, S], [S, S, 0, S], [S, M, M, S], [S, 0, S, S], [S, 0, M, S], [S, 0, 0, S]]
    O = [[M, S, S, M], [S, 0, 0, S], [S, 0, 0, S], [S, 0, 0, S], [S, 0, 0, S], [M, S, S, M]]
    V = [[S, 0, 0, S], [S, 0, 0, S], [S, 0, 0, S], [M, S, S, M], [0, S, S, 0], [0, M, M, 0]]
    for x0, g in ((0, N), (5, O), (10, V), (15, O)):
        for dy, linha in enumerate(g):
            for dx, al in enumerate(linha):
                if al:
                    a2[5 + dy, x0 + dx] = (255, 0, 0, al)
    out["sg_new.gim"] = Image.fromarray(a2, "RGBA")
    # al_new: selo vermelho "NEW" do Álbum (Extras) — texto branco fino geométrico, 11 px de altura (y 17–27, x 4–38)
    a = np.array(jp("al_new.gim.gz"))
    branco = (a[..., 3] > 100) & (a[..., :3].min(2) > 170)
    branco[:, 41:] = False
    a = at.remover(a, at.dilatar_mask(branco, 1), raio=3)          # inpaint: mantém o degradê do selo
    im = Image.fromarray(a, "RGBA")
    # 31/10 (pedido do Mike): fonte menor para sobrar margem no círculo (x 1–41, y 1–41, centro 21); antes ia de x 3 a 39, quase na borda
    selo = np.array(im)
    est = Estilo("geometrica_demi", 11, tam_min=8, cor=BRANCO, espaco=-0.8)
    at.escrever(im, (-9, 11, 51, 31), "NOVO", est, tam=11)
    tinta = np.abs(np.array(im).astype(int) - selo).sum(2) > 150
    xs, ys = np.where(tinta.any(0))[0], np.where(tinta.any(1))[0]
    # círculo ajustado à borda: centro (20,83; 20,81), raio 20,15: as letras ficam em y 17–25, centro 21
    dx, dy = int(round(21 - (xs.min() + xs.max()) / 2)), int(round(21 - (ys.min() + ys.max()) / 2))
    im = Image.fromarray(selo, "RGBA")
    at.escrever(im, (-9 + dx, 10 + dy, 51 + dx, 31 + dy), "NOVO", est, tam=11)
    out["al_new.gim.gz"] = na_paleta_jp("al_new.gim.gz", im)
    return out


def cursores_e_dicas():
    """Inglês do próprio JP com função de interface (como "tips" → "Dicas" no envpsp, NEW → NOVO):
    * sg_go 「Go」: balão vermelho que aponta o item escolhido no menu Sistema (START) → "Ir" (mesma fonte arredondada
      branca, centrado na esfera; o texto JP sai por inpaint, que preserva o degradê e o brilho da esfera);
    * sg_page 「page」: balão de página (o número entra embaixo, sg_number) → "página" (minúsculas, como o JP);
    * sg_hint_good/bad 「Good!!」/「BAD!」: dicas da Conversa a Dois (opção 「ツーショットヒント」 = Dicas da Conversa a
      Dois: indica se o momento é bom ou ruim para a réplica) → "Boa!!" / "Ruim!", letras brancas de estêncil gasto
      sobre a pincelada, com a mesma inclinação (o desgaste é a própria textura do JP, reaplicada)."""
    out = {}
    for nome, txt, caixa, tam in (("sg_go.gim", "Ir", (1, 9, 30, 22), 12), ("sg_page.gim", "página", None, 9)):
        a = np.array(jp(nome))
        branco = (a[..., :3].min(2) > 170) & (a[..., 3] > 60)
        branco[:, :] &= np.arange(a.shape[0])[:, None] < 22
        a = at.remover(a, at.dilatar_mask(branco, 1), raio=3)
        im = Image.fromarray(a, "RGBA")
        if caixa:
            at.escrever(im, caixa, txt, Estilo("arred_negrito", tam, tam_min=7, cor=BRANCO))
        else:
            # "página": centrada no CENTRO DO CÍRCULO (x 26,9, medido nas linhas sem a ponta decorativa), não na
            # textura nem na caixa (antes ficava torta e encostando na borda — Mike); base como a do "page"
            # M PLUS Rounded Black 9: branco cheio e nítido como o "page" (a Bold ficava apagada nesse tamanho)
            cam, mm = ornamentos.letreiro(64, 48, txt, "arred_preto", tam, cor=BRANCO)
            ornamentos.colocar_letreiro(im, cam, mm, 26.9, 17)
        out[nome] = im
    # letreiro JP: letras brancas finas (~1 px de traço), ~9 px de altura, inclinadas como a pincelada, na área x 10–51,
    # y 4–18. Histórico (23/10, Mike): 1ª versão cheia e grossa com ruído; 2ª vazada (parecia borda); agora fina e cheia.
    import cv2
    # 23/10 (Mike): MAIÚSCULAS e o mesmo espaço/posição do JP — GOOD!! x 10–51 (42 px), BAD! x 14–45 (32 px), y 4–18,
    # centros (30,5; 11) e (29,5; 11), inclinação medida 7,3–7,6°; letras brancas finas (~1 px), sem contorno
    # 23/10 (Mike, rodada final): "BOA!!" aprovado como está; "RUIM!" acompanha o mesmo corpo e o mesmo espaçamento do
    # "BOA!!" (antes saía menor por caber nos 32 px do "BAD!"), centrado no selo — mesma presença visual
    corpo_boa = None
    for nome, txt, larg, cx_, cy_, ang_ in (("sg_hint_good.gim", "BOA!!", 42, 30.5, 11, 7.3),
                                            ("sg_hint_bad.gim", "RUIM!", None, 29, 9.5, 7.6)):
        # 31/10: únicos P4 do jogo, e o decodificador GIM vendorizado inverte as metades do byte em P4: cada par de pixels sai trocado, o que
        # embaralhava letras e bordas da pincelada (o original é 「GOOD♥」 / 「BAD!」 limpos; confirmado no PPSSPP, v67_p8_JP_P4)
        a = np.array(jp(nome))
        a[:, 0::2], a[:, 1::2] = a[:, 1::2].copy(), a[:, 0::2].copy()
        original = a.copy()
        afinar, ss_ = (AFINAR_RUIM, 16) if nome == "sg_hint_bad.gim" else (AFINAR_DICA, 4)    # 16× permite o ajuste fino; BOA!! fica como aprovado
        rgb = a[..., :3].astype(int)
        branco = (rgb.min(2) > 150) & (a[..., 3] > 60)
        cor_pincel = amostra(a, (a[..., 3] > 200) & ~at.dilatar_mask(branco, 1))
        m = at.dilatar_mask(branco, 1) & (a[..., 3] > 60)
        a[m, :3] = cor_pincel[:3]
        im = Image.fromarray(a, "RGBA")
        # letreiro JP = marcador irregular e lúdico (traço ~2 px, falhas, base saltitante) → Permanent Marker (Apache 2.0; caixa alta nítida), letras de
        # ~11 px como o JP, largura medida por espaçamento (23/10: as versões lisa-fina e vazada ficaram simples demais)
        def girar(tam_, esp_):
            cam, mm = ornamentos.letreiro(96, 48, txt, "marcador", tam_, espaco=esp_, negrito=afinar, ss=ss_)
            cam = cam.rotate(ang_, Image.BICUBIC, center=(48, 24))
            mm = np.array(Image.fromarray((mm * 255).astype(np.uint8)).rotate(ang_, Image.BICUBIC, center=(48, 24))) / 255
            xs_ = np.where((mm > 0.4).any(0))[0]
            return cam, mm, xs_.max() - xs_.min() + 1
        # maior corpo (altura até ~11 px, a do JP) cuja largura natural cabe na medida do JP; o que sobrar vira respiro
        # entre letras — nunca espaçamento negativo (espremia o "RUIM!")
        if corpo_boa:
            # 23/10 (Mike, 2ª rodada): com o MESMO corpo do "BOA!!" o "RUIM!" ficava maior na tela (47×17 px contra
            # 42×15: o "M" é largo e a inclinação numa palavra mais longa aumenta a altura) e encostava na pincelada →
            # o maior corpo até o do "BOA!!" que cabe com ≥ 1 px de folga até a borda da pincelada, na posição de maior
            # folga (corpo 15: 44×16 px, letras quase da altura das do "BOA!!")
            from scipy import ndimage
            dist_p = ndimage.distance_transform_edt(a[..., 3] > 200)
            for tam_ in range(corpo_boa[0], corpo_boa[0] - 4, -1):
                esp = corpo_boa[1]
                cam, mm, L = girar(tam_, esp)
                ys_ = np.where((mm > 0.4).any(1))[0]
                melhor = None
                for cx_t in np.arange(26, 33, 0.5):
                    for cy_t in np.arange(8, 13, 0.5):
                        t_ = Image.new("RGBA", im.size, (0, 0, 0, 0))
                        ornamentos.colocar_letreiro(t_, cam, mm, cx_t, cy_t + (ys_.max() - ys_.min()) / 2)
                        cob = np.array(t_)[..., 3] > 100
                        nota = (dist_p[cob].min(), np.percentile(dist_p[cob], 10))
                        if melhor is None or nota > melhor[0]:
                            melhor = (nota, cx_t, cy_t)
                if melhor[0][0] >= 1:
                    break
            cx_, cy_ = melhor[1], melhor[2]
        else:
            for tam_ in range(20, 6, -1):
                cam, mm = ornamentos.letreiro(96, 48, txt, "marcador", tam_, negrito=afinar, ss=ss_)
                ys_ = np.where((mm > 0.5).any(1))[0]
                if ys_.max() - ys_.min() + 1 <= 12 and girar(tam_, 0)[2] <= larg:
                    break
            esp = 0.0
            for _ in range(10):
                cam, mm, L = girar(tam_, esp)
                if abs(L - larg) <= 0.5:
                    break
                esp = max(0.0, esp + (larg - L) / (len(txt) - 1))
            corpo_boa = (tam_, esp)
        ys_ = np.where((mm > 0.4).any(1))[0]
        ornamentos.colocar_letreiro(im, cam, mm, cx_, cy_ + (ys_.max() - ys_.min()) / 2)
        if nome == "sg_hint_good.gim":
            # 31/10 (decisão do Mike): BOA♥ como o GOOD♥ do JP. O "BOA" aprovado fica como está (termina em x 43); de x 46 em diante, onde iam os "!!",
            # entram os pixels do próprio original: coração e pincelada
            arr = np.array(im)
            arr[:, 46:] = original[:, 46:]
            arr[12:, 44:] = original[12:, 44:]                 # o pingo do "!" descia até x 45; ali o "A" já acabou
            im = Image.fromarray(arr, "RGBA")
        out[nome] = im
    return out


at.FONTES.setdefault("bs_bold", (ROOT / "ferramentas" / "fontes" / "bigshouldersdisplay" / "BigShouldersDisplay.ttf", "Bold"))
at.FONTES.setdefault("marcador", ROOT / "ferramentas" / "fontes" / "permanentmarker" / "PermanentMarker-Regular.ttf")


def icones_ore(pequeno=(0.5, 1.1), edicao_mike=True):
    """os_icon (canto superior esquerdo, ao lado do ícone da palavra-chave O.R.E. disponível — conferido no PPSSPP na
    Fuga de emergência, testes/visuais/sondar_ore2): 6 quadros animados.
      「SELECT」 (direcional com ← e → acendendo): instrução genérica — escolher a palavra-chave com o direcional
                 (→ abre a escolha) → "ESCOLHA";
      「SET?」   (botão □): aplicar a palavra-chave com □? → "USAR?" (o jogo chama o uso das O.R.E. de 使用: "Pode ser
                 usada", envpsp);
      「SET!!」  (estouro vermelho, depois de □): aplicado → "USOU!!" (ver abaixo).
    Letras brancas condensadas no mesmo corpo (6 px nas plaquinhas; 10 px no estouro pequeno; no grande, menor que os
    16 px do JP para caber nos 39 px que o jogo recorta);
    o texto JP sai trocando cada pixel branco pela cor da plaquinha na mesma linha."""
    from collections import Counter
    a = np.array(jp("os_icon.gim"))

    def limpar(y0, y1, x0, x1, cor_padrao=None):
        for y in range(y0, y1):
            linha = a[y, x0:x1]
            br = (linha[:, :3].min(1) > 150) & (linha[:, 3] > 30)
            if not br.any():
                continue
            cands = [tuple(v) for v, m in zip(linha, ~br & (linha[:, 3] > 200)) if m]
            cor = Counter(cands).most_common(1)[0][0] if cands else cor_padrao
            linha[br] = cor
    for f in (0, 1):                                   # ESCOLHA (plaquinha verde)
        limpar(29 + 40 * f, 39 + 40 * f, 5, 35)
    for f in (2, 3):                                   # USAR? (plaquinha laranja)
        limpar(109 + 40 * (f - 2), 119 + 40 * (f - 2), 8, 31)
    limpar(175, 187, 6, 37)                            # quadro pequeno do estouro
    # quadro grande: o jogo recorta o quadro na largura do JP (x 0–39; conferido no PPSSPP — uma placa mais larga
    # saiu cortada) → o texto fica dentro da mesma placa
    vermelho = tuple(int(v) for v in np.median(a[214:226, 10][:, :3], 0)) + (255,)
    limpar(211, 229, 0, 40, vermelho)
    im = Image.fromarray(a, "RGBA")
    est = Estilo("cond_extra", 30, tam_min=4, cor=BRANCO)
    for f in (0, 1):
        ornamentos.escrever_ss(im, (5, 30 + 40 * f, 34, 38 + 40 * f), "ESCOLHA", est, ss=6)
    for f in (2, 3):
        ornamentos.escrever_ss(im, (8, 110 + 40 * (f - 2), 31, 118 + 40 * (f - 2)), "USAR?", est, ss=6)
    # 「SET!!」 → "USOU!!" (23/10). Revisão: SET = aplicar/equipar o registro O.R.E. (Dengeki: レコードを「セット」して
    # 会話; o jogo chama o uso de 使用). Preferência do Mike: "USADO!!" (masc., registro) — mas com 7 sinais contra 5 só
    # cabe com ~80% da altura do JP e fica pequeno/ilegível no quadro pequeno (comparação em imagens_qa.tsv);
    # "USOU!!" diz o mesmo ("usou o registro"), é curto e natural, neutro em gênero e cabe na ALTURA CHEIA do JP.
    # Medidas do JP: quadro pequeno 25×10 px (x 8–32, base 185), grande 36×16→15 px (x 2–37, base 227; o jogo recorta
    # em 39 px). Gótica condensada tipo Impact (Big Shoulders Display Bold, OFL) engrossada 0,5 px (peso do "SET!!"),
    # contorno fino no vermelho da placa (um contorno escuro listrava as letras).
    # quadro pequeno: sem engrossar e com respiro entre as letras (engrossado, virava um bloco branco; no JP há
    # vermelho entre as letras); grande: engrossado 0,5 px. Borda no vermelho do próprio estouro (255,0,0) → fundido.
    # 25/10 (Mike): no quadro pequeno o "USOU!!" ficava fino demais (93 px brancos contra 134 do "SET!!") → engrossado
    # 0,5 px com mais respiro entre as letras (1,1 px; senão viram um bloco branco): 145 px brancos, 29 px de largura
    # (antes 26 — o pequeno aumento de comprimento permitido)
    for (alvo_a, x0_, x1_, base_, neg_, esp_) in ((10, 8, 32, 185) + tuple(pequeno), (15, 2, 37, 227, 0.5, 0.0)):
        for tam_ in range(6, 40):
            cam, mm = ornamentos.letreiro(64, 64, "USOU!!", "bs_bold", tam_, espaco=esp_, negrito=neg_,
                                          contornos=[(0.7, (255, 0, 0, 255))])
            ys_ = np.where((mm > 0.5).any(1))[0]
            if ys_.max() - ys_.min() + 1 >= alvo_a:
                break
        ornamentos.colocar_letreiro(im, cam, mm, (x0_ + x1_) / 2, base_)
    # 25/10 (Mike, edição pixel a pixel no Paint): no quadro pequeno, texto 1 px à direita (centralizado no estouro), o
    # 2º "!" colado ao 1º, a linha entre haste e ponto dos "!!" em vermelho (como no "SET!!") e 2 pixels vermelhos no
    # "S" (fecho do traço de cima e sob a ponta inicial). A edição dele (reduzida a 1:1, origem (2, 167) do os_icon, sobre
    # fundo cinza 60) está em traducao/disco1/sistema/ref_mike/ e é aplicada na faixa do texto, só onde o estouro é
    # opaco (lá a cor sobre o cinza é a cor real); fora disso o pixel do estouro JP fica
    if not edicao_mike:
        return {"os_icon.gim": im}
    ref = np.array(Image.open(ROOT / "traducao" / "disco1" / "sistema" / "ref_mike" / "usou_pequeno_mike_x2_y167.png")
                   .convert("RGB")).astype(int)
    q = np.array(im)
    a_jp = np.array(jp("os_icon.gim"))[..., 3]
    for ry in range(175 - 167, 187 - 167):
        for rx in range(ref.shape[1]):
            y_, x_ = 167 + ry, 2 + rx
            p_ = ref[ry, rx].astype(float)
            if a_jp[y_, x_] == 255:                          # estouro opaco: a cor sobre o cinza é a cor real
                q[y_, x_, :3], q[y_, x_, 3] = p_, 255
            elif np.abs(p_ - 60).max() < 12:                 # fundo na edição → transparente
                q[y_, x_] = 0
            else:                                            # borda: desfaz a mistura com o cinza 60 (α pelo canal R)
                a_ = float(np.clip((p_[0] - 60) / 195, 0.05, 1)) if p_.min() < 200 else 1.0
                q[y_, x_, :3] = np.clip((p_ - (1 - a_) * 60) / a_, 0, 255)
                q[y_, x_, 3] = int(round(a_ * 255))
    # 25/10, 2ª edição do Mike (sobre a captura do jogo 10×, quadro em (54,31); guardada em ref_mike/
    # usou_pequeno_mike2_x10_jogo54_31.png): o "S" (antes 4 px, x 13–16, entrada/saída do traço estranhas) redesenhado
    # com ~4,9 px, e o "U" + a borda esquerda da placa levados ~0,6 px para a esquerda (centraliza o conjunto); do "O" em
    # diante nada muda. Em 1:1: linhas 175–186, colunas x ≤ 11 deslocadas 1 px para a esquerda (borda em x 5, "U" em
    # x 6–10, vão em x 11)
    for y_ in range(175, 187):
        q[y_, 1:12] = q[y_, 2:13].copy()
    # 25/10, 3ª edição do Mike = versão FINAL, copiada exatamente (pedido dele: "não reinterpretar"): ele desborrou e
    # ajustou letra por letra sobre a captura do jogo 10× da versão acima (quadro em (54,31) = ícone (2,167); grade
    # exata de 10 px). Reduzida a 1:1 pela cor majoritária de cada bloco (ref_mike/usou_pequeno_mike3_1x1_jogo54_31.png)
    # e aplicada em todos os pixels opacos da placa (lá a cor da captura é a cor real); bordas semitransparentes e o
    # resto do ícone ficam como estão (ele não mexeu fora da placa)
    ref3 = np.array(Image.open(ROOT / "traducao" / "disco1" / "sistema" / "ref_mike" /
                               "usou_pequeno_mike3_1x1_jogo54_31.png").convert("RGB"))
    for y_ in range(175, 187):
        for x_ in range(2, 42):
            if q[y_, x_, 3] == 255:
                q[y_, x_, :3] = ref3[y_ - 167, x_ - 2]
    # 25/10, 4ª edição do Mike (FINAL; "copiar pixel por pixel"), feita sobre a captura da folha SVG no navegador
    # (ref_mike/usou_mike4_folha_captura.png): quadro pequeno (8× → 5,12 px/pixel na captura) e quadro GRANDE (6× → 3,97)
    # retocados. Reduzidos a 1:1 pelo centro de cada bloco (fora das áreas editadas a captura bate 100 % com o recurso) e
    # guardados sobre o cinza da folha (60 / 90). Só os pixels que ele mudou (> 2 níveis) são trocados, cada um com o MENOR
    # alfa que reproduz a cor dele sobre aquele cinza (borda semitransparente continua semitransparente). Pequeno: borda da
    # placa à direita (x 35) cheia e cantos x 5/x 34–35 preenchidos. Grande: borda esquerda 1 px à direita (haste do "U"
    # com 2 px), "!!" 1 linha mais altos, borda direita (x 38) cheia; a coluna x 0 da captura é a beira do painel da folha
    # (cinza 70 em todas as linhas) → transparente, coerente com o deslocamento da borda
    for arq_, bx_, by_, cinza_ in (("usou_mike4_pequeno_1x1_sobre60_os2_167.png", 2, 167, 60.0),
                                   ("usou_mike4_grande_1x1_sobre90_os0_205.png", 0, 205, 90.0)):
        ref4 = np.array(Image.open(ROOT / "traducao" / "disco1" / "sistema" / "ref_mike" / arq_).convert("RGB")).astype(float)
        h_, w_ = ref4.shape[:2]
        reg = q[by_:by_ + h_, bx_:bx_ + w_].astype(float)
        a_ = reg[..., 3:] / 255
        sobre_ = reg[..., :3] * a_ + cinza_ * (1 - a_)
        muda = np.abs(sobre_ - ref4).max(2) > 2
        if bx_ == 0:
            muda[:, 0] = False
            q[by_:by_ + h_, 0] = 0
        for ky, kx in zip(*np.where(muda)):
            p_ = ref4[ky, kx]
            al = float(np.clip(max(0.0, (1 - p_ / cinza_).max(), ((p_ - cinza_) / (255 - cinza_)).max()), 0, 1))
            if al < 0.01:
                q[by_ + ky, bx_ + kx] = 0
                continue
            cor_ = np.clip(np.round((p_ - (1 - al) * cinza_) / al), 0, 255)
            q[by_ + ky, bx_ + kx] = (*cor_.astype(np.uint8), int(round(al * 255)))
    im = Image.fromarray(q, "RGBA")
    # a textura é P8 (256 cores) e a imagem tem ~880; só os dois quadros do "USOU!!" já têm 370. O redutor padrão do
    # encoder (Fast Octree) desviava até 20–22 níveis nas bordas da edição do Mike; o libimagequant (sem pontilhado,
    # determinístico) fica em ≤ 13 / média < 1 e também erra menos nos quadros ESCOLHA/USAR? → reduz aqui, só no os_icon
    # (as outras imagens continuam no caminho padrão)
    im = im.quantize(256, method=Image.Quantize.LIBIMAGEQUANT, dither=Image.Dither.NONE).convert("RGBA")
    return {"os_icon.gim": im}


ESPECS = [indicadores, tela_push_start, cortes_conversa, missoes, tela_titulo, menus_bloco, carimbos_kyousuke, diversos, ajuda_bloco,
          cursores_e_dicas, icones_ore, lambda: ornamentos.gerar()]


# cópias do image_title com o mesmo conteúdo do image_main, mas com nome .gim.gz (conferido: GIM idêntico)
ALIASES_GZ = ("sg_go.gim", "sg_page.gim", "sg_new.gim")


def gerar():
    OUT.mkdir(parents=True, exist_ok=True)
    n = 0
    feitos = set()
    for fn in ESPECS:
        for nome, im in fn().items():
            im.save(OUT / f"{nome}.png")
            feitos.add(f"{nome}.png")
            n += 1
            if nome in ALIASES_GZ:
                im.save(OUT / f"{nome}.gz.png")
                feitos.add(f"{nome}.gz.png")
                n += 1
    # o build aplica TODO PNG desta pasta: um recurso que deixou de ser gerado (ex.: os CUT_ORN "Pegou!") não pode ficar
    velhos = [p for p in OUT.glob("*.png") if p.name not in feitos]
    for p in velhos:
        p.unlink()
    print(n, "imagens ->", OUT, f"({len(velhos)} antigas removidas)" if velhos else "")


def comparar():
    """JP × PT lado a lado, 1:1 e 2×, sobre fundo escuro e claro (para ver contornos e transparência)."""
    CMP.mkdir(parents=True, exist_ok=True)
    for nome in ORIGEM:
        j = jp(nome)
        p = Image.open(OUT / f"{nome}.png").convert("RGBA")
        W, H = j.size
        sh = Image.new("RGBA", (W * 2 + 12, H * 2 + 12), (0, 0, 0, 0))
        for k, cor in enumerate(((52, 52, 58, 255), (205, 205, 195, 255))):
            for c, im in enumerate((j, p)):
                fundo = Image.new("RGBA", (W, H), cor)
                fundo.alpha_composite(im)
                sh.alpha_composite(fundo, (c * (W + 12), k * (H + 12)))
        sh.save(CMP / f"{nome}_1x.png")
        sh.resize((sh.width * 2, sh.height * 2), Image.NEAREST).save(CMP / f"{nome}_2x.png")
    print("comparações em", CMP)


if __name__ == "__main__":
    gerar()
    if len(sys.argv) > 1 and sys.argv[1] == "comparar":
        comparar()
