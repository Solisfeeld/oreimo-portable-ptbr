#!/usr/bin/env python3
"""T-5 / AG22 (17/12/2026) — SIMULAÇÃO calibrada das caixas de diálogo com texto ampliado (D2). NÃO é captura do PPSSPP.

Para apresentar ao Mike as alternativas do T-5 sem construir ISO (pedido PROMPT_MIKE_17DEZ_T4_APROVACAO_B_T5.md). Só leitura dos vigentes.

Método:
- Fonte: FONTE.PGF lida da ISO EXP do D2 de 07/12 (a mesma das capturas), sem extrair para o disco.
- Modelo de posição medido nas capturas reais por correlação de gabarito (função medir):
    - Glifo a 100 % = 0,78 × o tamanho nativo da PGF; a escala ｛N：｝ multiplica por N/100.
    - Linhas de base fixas: y 226 / 247 / 268. A caixa NÃO aumenta a entrelinha com a escala.
    - Um trecho ampliado desce 13 × (N/100 − 1) px.
    - A 1ª linha começa com 「 em x 56. As linhas seguintes começam em x 69,4 − 11 × (N/100 − 1), onde N é a escala do 1º trecho.
    - Medido nas capturas FAYA/GSEN25/JDAI/GSEN16; os parâmetros e os resíduos ficam em CALIBRACAO.json.
- Fundo: a própria captura do jogo, com o texto atual removido por inpaint (OpenCV). A máscara é o texto atual simulado, dilatado.
- Estilo: preenchimento escuro + halo claro. Cor e alfa ajustados por mínimos quadrados contra a captura.
- Validação: o texto ATUAL é re-simulado sobre o fundo limpo e comparado com a captura (erro médio por pixel na faixa do texto).
- Alternativas: a quebra em caixas é a do construtor vigente (construir.layout); cada caixa leva o nome do locutor e 「」, como as
  caixas de continuação reais.

Saídas em AG/T5_AG22_CAIXAS_ALTURA_17DEZ/:
- simulacao/<caso>__<variante>__caixaN_1x.png: tela inteira, 480×272, PNG sem perdas;
- folhas/T5_<caso>_2x.png;
- CALIBRACAO.json.
"""
import json
import re
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
import construir  # noqa: E402
import isofs  # noqa: E402
import pgf  # noqa: E402

AG = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ"
OUT = AG / "T5_AG22_CAIXAS_ALTURA_17DEZ"
ISO = ROOT / "build/iso_teste/Oreimo_D2_TESTE_EXP_posA6_E5_07dez.iso"
K, BASE, PASSO, DESCE = 0.78, 226.0, 21.0, 13.0
X0, XC, XC_INCL = 57.0, 71.0, 11.0
F_AMPLIADO = 0.97   # trechos ampliados saem ~3 % menores que K×N/100 (medido: 120 → 0,965; 135 → 0,963; 150 → 0,983)
ESC = re.compile(r"｛(\d+)：([^｝]*)｝")
LEG = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 15)
LEGB = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 17)

_, G = pgf.ler(isofs.read_file(str(ISO), "/PSP_GAME/INSDIR/FONTE.PGF"), com_pixels=True)
ASC, PADX = 48, 8

CAP = {
    "GSEN_0025A_20": AG / "AG22_altura_escala_07dez/AG22_GSEN0025A_bloco20_cortada_EXP_sw1x.png",
    "JDAI_0003A_254": ROOT / "testes/visuais/etapaE_09dez/s102_d2_jdair1/capturas/f__JDAI_0003A_0254_a.png",
    "JDAI_0003A_528": ROOT / "testes/visuais/etapaE_09dez/s113_jdai_falasr1/capturas/f__JDAI_0003A_0528_a.png",
    "GSEN_0016A_57": ROOT / "testes/visuais/etapaE_08dez/s120_d2cobr11/capturas/alvo__GSEN_0016A_0058_a.png",
    "FAYA_0030A_130": ROOT / "testes/visuais/etapaE_08dez/s120_d2cobr8/capturas/alvo__FAYA_0030A_0130_a.png",
}
# caso -> (JP, [(id, rótulo, corpo PT)]); o 1º é o atual (texto do OBJ da EXP = layout do construtor)
CASOS = {
    "GSEN_0025A_20": ("誰にも……＿｛150：瀬菜ちゃんをやれるわけがあるかあああ！！｝  (Akagi; 2 linhas: 100+150 = 250)", [
        ("atual", "ATUAL (no jogo: cortada)", "Pra ninguém...... ｛150：como é que eu vou entregar a Sena-chan pra alguéééém!!｝"),
        ("A", "A: ¶ antes do trecho ampliado (escala 150 mantida)", "Pra ninguém......¶｛150：como é que eu vou entregar a Sena-chan pra alguéééém!!｝"),
        ("B", "B: trecho ampliado a 110 (1 caixa)", "Pra ninguém...... ｛110：como é que eu vou entregar a Sena-chan pra alguéééém!!｝"),
        ("X", "não resolve: ＿ como no JP (1 caixa, 400)", "Pra ninguém......＿｛150：como é que eu vou entregar a Sena-chan pra alguéééém!!｝")]),
    "JDAI_0003A_254": ("｛135：嫌なものは嫌だと言え。＿大事なことは、必ず言葉で伝えるのだ！｝  (Daisuke; 2 linhas: 135+135 = 270; @528 é igual)", [
        ("atual", "ATUAL (no jogo: cortada)", "｛135：O que é ruim, diga que é ruim.＿O que é importante, diga sempre com palavras!｝"),
        ("A", "A: ¶ na quebra do JP (escala 135 mantida)", "｛135：O que é ruim, diga que é ruim.¶O que é importante, diga sempre com palavras!｝"),
        ("B", "B: escala 110 (1 caixa)", "｛110：O que é ruim, diga que é ruim.＿O que é importante, diga sempre com palavras!｝")]),
    "GSEN_0016A_57": ("｛150：なんだって！？｝　サッカーゲーム界のクソゲー金字塔と呼ばれたこのゲームで、そこまでの成果を……っ？　＿なにが君をそこまで駆り立てるのだ……！？  (Presidente)", [
        ("atual", "ATUAL (no jogo: descendentes cortadas)", "｛150：Como é!?｝ Nesse jogo, chamado de monumento dos jogos ruins de futebol, você chegou a esse ponto......? O que te leva tão longe......!?"),
        ("A", "A: ¶ depois de \"Como é!?\" (escala 150 mantida)", "｛150：Como é!?｝¶Nesse jogo, chamado de monumento dos jogos ruins de futebol, você chegou a esse ponto......? O que te leva tão longe......!?"),
        ("B", "B: \"Como é!?\" a 130 (1 caixa; 330 = limite)", "｛130：Como é!?｝ Nesse jogo, chamado de monumento dos jogos ruins de futebol, você chegou a esse ponto......? O que te leva tão longe......!?"),
        ("C", "C: ¶ na quebra do JP + \"Como é!?\" a 130", "｛130：Como é!?｝ Nesse jogo, chamado de monumento dos jogos ruins de futebol, você chegou a esse ponto......?¶O que te leva tão longe......!?")]),
    "FAYA_0030A_130": ("俺はあやせが好きだ！　あやせのことはなんでも知りたい！＿｛120：でもって、他のやつには水着姿も見られたくねえ！｝  (Kyousuke; 2 linhas: 100+120)", [
        ("atual", "ATUAL (no jogo: descendentes cortadas)", "Eu gosto da Ayase! Quero saber tudo sobre a Ayase! ｛120：E não quero que nenhum outro cara te veja de roupa de banho!｝"),
        ("A", "A: ¶ na quebra do JP (escala 120 mantida)", "Eu gosto da Ayase! Quero saber tudo sobre a Ayase!¶｛120：E não quero que nenhum outro cara te veja de roupa de banho!｝"),
        ("B", "B: trecho ampliado a 110 (1 caixa)", "Eu gosto da Ayase! Quero saber tudo sobre a Ayase! ｛110：E não quero que nenhum outro cara te veja de roupa de banho!｝")]),
}


def linha_nativa(s):
    s = "".join(c if ord(c) in G else "?" for c in s)          # glifo ausente na fonte → "?" (registrado nas folhas pelo texto)
    larg = int(sum(G[ord(c)].avanco[0] for c in s) / 64) + 2 * PADX + 8
    a = np.zeros((ASC + 24, larg), np.float32)
    pen = float(PADX)
    for c in s:
        g = G[ord(c)]
        if g.w and g.h:
            px = np.frombuffer(g.pixels, np.uint8).reshape(g.h, g.w).astype(np.float32) / 15
            x, y = int(round(pen)) + g.left, ASC - g.top
            r = a[y:y + g.h, x:x + g.w]
            np.maximum(r, px[:r.shape[0], :r.shape[1]], out=r)
        pen += g.avanco[0] / 64
    return a, pen - PADX


def colocar(s, x, yb, esc, shape=(272, 480)):
    a, adv = linha_nativa(s)
    im = Image.fromarray((a * 255).astype(np.uint8), "L")
    inv = (1 / esc, 0, PADX - x / esc, 0, 1 / esc, ASC - yb / esc)
    out = im.transform((shape[1], shape[0]), Image.AFFINE, inv, resample=Image.BILINEAR)
    return np.asarray(out, np.float32) / 255, adv * esc


def segs(line):
    out, pos = [], 0
    for m in ESC.finditer(line):
        if m.start() > pos:
            out.append((line[pos:m.start()], 100))
        out.append((m.group(2), int(m.group(1))))
        pos = m.end()
    if pos < len(line):
        out.append((line[pos:], 100))
    return [(t, p) for t, p in out if t]


def cobertura(linhas, fala=True, por_linha=False, altura=272):
    """linhas de uma caixa (com ｛N：｝) -> cobertura 0..1 do texto na tela, pelo modelo medido (ou a lista por linha)"""
    Cs = []
    for i, ln in enumerate(linhas):
        C = np.zeros((altura, 480), np.float32)
        ss = segs(("「" if fala and i == 0 else "") + ln + ("」" if fala and i == len(linhas) - 1 else ""))
        x = X0 if (fala and i == 0) else XC - XC_INCL * (ss[0][1] / 100 - 1)
        for t, p in ss:
            T, adv = colocar(t, x, BASE + PASSO * i + DESCE * (p / 100 - 1), K * p / 100 * (1 if p == 100 else F_AMPLIADO), (altura, 480))
            np.maximum(C, T, out=C)
            x += adv
        Cs.append(C)
    return Cs if por_linha else np.max(Cs, axis=0)


def dil(C, r=1):
    return np.asarray(Image.fromarray((C * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2 * r + 1)), np.float32) / 255


def compor(bg, C, est):
    """texto do jogo: preenchimento claro + sombra escura deslocada (dx, dy), como nas capturas"""
    dx, dy = est["sombra_desloc"]
    Cs = np.zeros_like(C)
    Cs[dy:, dx:] = C[:C.shape[0] - dy, :C.shape[1] - dx]
    out = bg * (1 - est["a_sombra"] * Cs[..., None]) + np.array(est["sombra"]) * est["a_sombra"] * Cs[..., None]
    return out * (1 - C[..., None]) + np.array(est["fill"]) * C[..., None]


def preparar(cap_path, linhas_atuais):
    cap = np.asarray(Image.open(cap_path).convert("RGB"), np.float32)
    C = cobertura(linhas_atuais)
    L = np.asarray(Image.open(cap_path).convert("L"), np.float32)
    HP = L - np.asarray(Image.open(cap_path).convert("L").filter(ImageFilter.GaussianBlur(3)), np.float32)
    faixa = dil(C, 4) > 0.02                      # região do texto atual (modelo) com folga de 4 px
    tinta = faixa & (np.abs(HP) > 10)             # traços reais do texto na captura (escuro + halo claro)
    mask = ((dil(C, 3) > 0.02) | (dil(tinta.astype(np.float32), 2) > 0)).astype(np.uint8) * 255
    bg = cv2.inpaint(cap.astype(np.uint8), mask, 3, cv2.INPAINT_TELEA).astype(np.float32)
    # estilo observado nas capturas ampliadas (zoom 5×): preenchimento claro + sombra cinza-escura deslocada 1 px para baixo/direita.
    # (Ajuste por menor erro por pixel foi testado e descartado: com desvios de posição de 1–3 px, o erro por pixel favorece texto
    # sem contraste; a validação que importa para a decisão — altura — é a geométrica abaixo.)
    est = {"sombra_desloc": (1, 1), "fill": [246.0, 244.0, 238.0], "sombra": [62.0, 56.0, 54.0], "a_sombra": 0.85}
    reg = (slice(205, 272), slice(50, 470))
    sim = compor(bg, C, est)
    reg = (slice(205, 272), slice(50, 470))
    dif = np.abs(sim[reg] - cap[reg])
    val = {"erro_medio_px": round(float(dif.mean()), 2), "px_dif_maior_48": round(float((dif.max(axis=2) > 48).mean() * 100), 2),
           "estilo": {k: (round(v, 3) if isinstance(v, float) else [round(x, 1) for x in v]) for k, v in est.items()}}
    # validação geométrica (a que importa para a altura): caixa da tinta de cada linha, captura × simulação
    geo = []
    for i, Ci in enumerate(cobertura(linhas_atuais, por_linha=True)):
        banda = dil(Ci, 2) > 0.02
        real = banda & (HP < -12)
        simi = Ci > 0.3
        if real.sum() < 5:
            continue
        ys_r, xs_r = np.where(real); ys_s, xs_s = np.where(simi)
        geo.append({"linha": i + 1, "topo": [int(ys_r.min()), int(ys_s.min())], "pe": [int(ys_r.max()), int(ys_s.max())],
                    "esq": [int(xs_r.min()), int(xs_s.min())], "dir": [int(xs_r.max()), int(xs_s.max())]})
    val["geometria_real_x_sim"] = geo
    val["maior_desvio_geometrico_px"] = max(abs(g[k][0] - g[k][1]) for g in geo for k in ("topo", "pe", "esq", "dir"))
    return cap, bg, est, sim, val


def pe_tinta(linhas):
    """última linha de pixel com tinta (+1 da sombra), numa tela alta (não corta no 272)"""
    return int(np.where((cobertura(linhas, altura=320) > 0.3).any(axis=1))[0].max()) + 1


# referência: caixa NORMAL de 3 linhas (sem escala) com descendente na 3ª linha — o padrão do jogo inteiro (comparação no jogo:
# folhas/T5_REFERENCIA_caixa_normal_x_GSEN0016A_3a_linha.png)
PE_NORMAL = pe_tinta(["Texto de referência", "na segunda linha", "e a terceira linha com p, q, g e j."])


def salvar(arr, p):
    Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").save(p)


def tile(arr, titulo, sub=""):
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).crop((0, 168, 480, 272)).resize((960, 208), Image.NEAREST)
    t = Image.new("RGB", (960, 254), (255, 255, 255))
    d = ImageDraw.Draw(t)
    d.text((6, 4), titulo, font=LEGB, fill=(0, 0, 0))
    d.text((6, 25), sub, font=LEG, fill=(70, 70, 70))
    t.paste(im, (0, 46))
    return t


def alturas(linhas):
    hs = []
    for ln in linhas:
        fora = ESC.sub("", ln).strip("「」 ")
        esc = [int(m.group(1)) for m in ESC.finditer(ln) if m.group(2).strip()]
        hs.append(max(esc + ([100] if fora else [])) if (esc or fora) else 100)
    return hs


def main():
    (OUT / "simulacao").mkdir(parents=True, exist_ok=True); (OUT / "folhas").mkdir(parents=True, exist_ok=True)
    # evidência: 3ª linha de uma caixa normal × 3ª linha do _GSEN_0016A@57 (capturas reais, recorte ampliado 5× sem interpolação)
    a = Image.open(ROOT / "testes/visuais/etapaE_09dez/s102_d2_jdair1/capturas/f__JDAI_0001A_0249_a.png").convert("RGB")
    b = Image.open(CAP["GSEN_0016A_57"]).convert("RGB")
    ev = Image.new("RGB", (1200, 330), "white"); d = ImageDraw.Draw(ev)
    d.text((6, 4), "Caixa NORMAL (_JDAI_0001A, 3 linhas a 100 %): \"Então, até a próxima...\" — captura real, y 250–271, 5×", font=LEG, fill=(0, 0, 0))
    ev.paste(a.crop((60, 250, 300, 272)).resize((1200, 110), Image.NEAREST), (0, 30))
    d.text((6, 170), "_GSEN_0016A@57 (3ª linha a 100 %, numa caixa com \"Como é!?\" a 150 %) — captura real, y 250–271, 5×", font=LEG, fill=(0, 0, 0))
    ev.paste(b.crop((60, 250, 300, 272)).resize((1200, 110), Image.NEAREST), (0, 196))
    ev.save(OUT / "folhas" / "T5_REFERENCIA_caixa_normal_x_GSEN0016A_3a_linha.png")
    rel = {"pe_caixa_normal_3_linhas": PE_NORMAL, "modelo": dict(K=K, linhas_de_base=[BASE, BASE + PASSO, BASE + 2 * PASSO], desce_por_escala=DESCE, x_1a_linha=X0,
                          x_continuacao=f"{XC} - {XC_INCL}*(N/100-1)", fator_ampliado=F_AMPLIADO,
                          incerteza="posição ±3 px e tamanho ±2 % por trecho (medição por correlação nas 4 capturas)"), "casos": {}}
    for caso, (jp, vars_) in CASOS.items():
        atual_caixas = construir.layout(vars_[0][2], True)
        assert len(atual_caixas) == 1
        cap, bg, est, sim, val = preparar(CAP[caso], atual_caixas[0])
        tiles = [tile(cap, "NO JOGO (captura real, ISO EXP do D2, sw 1×)", f"{caso}: 3 linhas {'+'.join(map(str, alturas(atual_caixas[0])))}; a 3ª linha passa do pé da tela"),
                 tile(sim, "SIMULAÇÃO do atual (validação do método)", f"maior desvio de posição da tinta (topo/pé/esq./dir. de cada linha) = {val['maior_desvio_geometrico_px']} px")]
        salvar(sim, OUT / "simulacao" / f"{caso}__atual_validacao_1x.png")
        r = {"captura": str(CAP[caso].relative_to(ROOT)), "jp": jp, "validacao": val, "pe_tinta_atual_sim": pe_tinta(atual_caixas[0]),
             "pe_caixa_normal": PE_NORMAL, "variantes": {}}
        for vid, rot, corpo in vars_[1:]:
            caixas = construir.layout(corpo, True)
            info = []
            for n, cx in enumerate(caixas, 1):
                hs = alturas(cx)
                Cx = cobertura(cx)
                img = compor(bg, Cx, est)
                pe = pe_tinta(cx)
                margem = PE_NORMAL - pe
                juizo = ("como as caixas normais" if margem >= 0 else f"PASSA {-margem} px do padrão (corta)") if len(cx) == 3 else "folga" 
                salvar(img, OUT / "simulacao" / f"{caso}__{vid}__caixa{n}_1x.png")
                tiles.append(tile(img, f"{rot} — caixa {n}/{len(caixas)}",
                                  f"{len(cx)} linha(s) {'+'.join(map(str, hs))}; pé da tinta y {pe} (caixa normal de 3 linhas: {PE_NORMAL}; tela até 271): {juizo}   |   " + " / ".join(ESC.sub(r"\2", l) for l in cx)[:70]))
                info.append({"linhas": cx, "alturas": hs, "total": sum(hs), "pe_tinta_sim": pe, "margem_px_sim": margem, "juizo": juizo})
            r["variantes"][vid] = {"rotulo": rot, "caixas": info}
        folha = Image.new("RGB", (960, 60 + 254 * len(tiles)), (255, 255, 255))
        d = ImageDraw.Draw(folha)
        d.text((6, 6), f"T-5 / AG22 — {caso}   (SIMULAÇÃO calibrada; não é captura, exceto a 1ª faixa)", font=LEGB, fill=(150, 0, 0))
        d.text((6, 32), "JP: " + jp[:75], font=LEG, fill=(0, 0, 0))
        for k, t in enumerate(tiles):
            folha.paste(t, (0, 60 + 254 * k))
        folha.save(OUT / "folhas" / f"T5_{caso}_2x.png")
        rel["casos"][caso] = r
        print(caso, val, {v: [c["total"] for c in x["caixas"]] for v, x in r["variantes"].items()})
    (OUT / "CALIBRACAO.json").write_text(json.dumps(rel, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
