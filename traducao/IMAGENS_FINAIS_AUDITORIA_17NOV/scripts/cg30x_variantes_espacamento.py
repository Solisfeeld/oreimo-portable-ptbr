#!/usr/bin/env python3
"""VARIANTES CORRETIVAS DE ESPAÇAMENTO dos CG30x aprovados (auditoria retrospectiva, 21/11). Os APROVADOS NÃO SÃO TOCADOS.
Cada variante parte da imagem APROVADA vigente e muda SÓ o vão dos pares indicados (+1 px entre núcleos):
  * as letras são as mesmas (glifos gravados da composição aprovada, …_pt_manual_glifos.npz), nas posições gravadas (…_pt_manual.json),
    deslocadas apenas pelo vão acrescentado; faixa inferior alinhada à esquerda (x inicial mantido), superior alinhada à direita;
  * sombra = a da versão aprovada (v2 por faixa); fundo = o fundo limpo aprovado (idêntico à aprovada fora do texto — conferido);
  * só a região da palavra alterada é redesenhada; cada pixel novo recebe a cor mais próxima da PALETA DA PRÓPRIA APROVADA (mesmo
    alfa): a paleta continua a mesma e nenhum pixel fora da região muda.
Saídas: candidatas/_variantes_CG30x_espacamento/<CG>_<nome>.png + variantes.json (+ ciclo PNG→GIM→PNG)
  build/venv/bin/python cg30x_variantes_espacamento.py [<CG>_<nome> ...]   (sem argumentos: todas)
"""
import hashlib, json, sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import auditoria_espacamento_cg30x as AU  # noqa: E402

DEST = C.OUT / "candidatas/_variantes_CG30x_espacamento"
# base das variantes ANTIGAS (auditoria de 21/11, antes dos ajustes aprovados) — mantém essas variantes reprodutíveis
BASE_ANTIGA = {n: f"{n}_pt_APROVADA_v2_sombra_20nov.png" for n in ("CG302A", "CG303A", "CG304A", "CG305A", "CG306A", "CG307A")}
BASE_ANTIGA["CG308A"] = "CG308A_pt_APROVADA_20nov.png"
K = {"CG302A": (0.502, 0.5), "CG303A": (0.507, 0.492), "CG304A": (0.493, 0.493), "CG305A": (0.5, 0.505), "CG306A": (0.494, 0.502),
     "CG307A": (0.347, 0.333), "CG308A": (0.495, 0.501), "CG309A": (0.497, 0.498), "CG310A": (0.496, 0.499), "CG311A": (0.504, 0.503)}
# (arquivo, nome, faixa, {par: +px}) — pares com DEFEITO confirmado e, separados, os SUSPEITOS para avaliação humana
VARIANTES = [
    ("CG302A", "esp_v1", "inferior", {"ia": 1, "na": 1}),
    ("CG303A", "esp_v1", "inferior", {"sã": 1}),
    ("CG304A", "esp_v1", "inferior", {"sã": 1}),
    ("CG305A", "esp_v1", "inferior", {"sã": 1, "ne": 1}),
    ("CG306A", "esp_v1", "inferior", {"sã": 1, "Sa": 1}),
    ("CG308A", "esp_v1", "inferior", {"sã": 1, "Ma": 1, "na": 1}),
    ("CG303A", "esp_sup_teste", "superior", {"nç": 1, "de": 1}),     # faixa superior (comum a todos): só demonstração no CG303A
    # ajustes pontuais pedidos pelo Mike (21/11), cada um SOZINHO sobre a aprovada vigente
    # ("CG304A", "kern_Ki-1", ...) DESCARTADA: par errado (o pedido era i-r); arquivo em _HISTORICO_CG30x/…_DESCARTADA_par_errado_21nov.png
    ("CG304A", "kern_ir-1", "inferior", {"ir": -1}),
    ("CG303A", "esp_sa+2", "inferior", {"sã": 2}),
    # a partir daqui: variantes sobre a VERSÃO VIGENTE (5º campo "vigente": base = AU.APROV e posições atuais das letras)
    ("CG304A", "esp_v2", "inferior", {"sã": 1}, "vigente"),
    ("CG305A", "esp_v2a", "inferior", {"sã": 1}, "vigente"),          # alternativa só com o "sã" (para comparar com esp_v1 = sã + ne)
    ("CG305A", "esp_v2b", "inferior", {"sã": 1, "ne": 1}, "vigente"),
    ("CG305A", "esp_v2c", "inferior", {"sã": 1, "on": 1, "ne": 1}, "vigente"),   # opção: o+n também, para o ritmo de "one" ficar uniforme
    ("CG306A", "esp_v2", "inferior", {"sã": 1}, "vigente"),          # sobre a vigente com S-a +1 px
    ("CG308A", "esp_v2a", "inferior", {"sã": 1}, "vigente"),
    ("CG308A", "esp_v2b", "inferior", {"sã": 1, "Ma": 1, "na": 1}, "vigente"),
    ("CG308A", "esp_v2c", "inferior", {"sã": 1, "Ma": 1, "an": 1, "na": 1, "mi": 1}, "vigente"),   # ritmo uniforme em "Manami"
    # faixa superior "Mudança de perspectiva" — protótipo no CG303A (vigente esp_v1); alinhada à direita (o fim não se move)
    ("CG303A", "sup_nc", "superior", {"nç": 1}, "vigente"),
    ("CG303A", "sup_de", "superior", {"de": 1}, "vigente"),
    ("CG303A", "sup_nc_de", "superior", {"nç": 1, "de": 1}, "vigente"),
    # opção 3 APROVADA pelo Mike (21/11): só d-e +1 px na faixa superior, aplicada a cada arquivo a partir da SUA vigente
    ("CG302A", "sup_de", "superior", {"de": 1}, "vigente"),
    ("CG304A", "sup_de", "superior", {"de": 1}, "vigente"),
    ("CG305A", "sup_de", "superior", {"de": 1}, "vigente"),
    ("CG306A", "sup_de", "superior", {"de": 1}, "vigente"),
    ("CG307A", "sup_de", "superior", {"de": 1}, "vigente"),
    ("CG308A", "sup_de", "superior", {"de": 1}, "vigente"),
    # novo pedido do Mike (21/11): u-d −1 px em "Mudança" — protótipo no CG303A (vigente esp_v1), sozinho e combinado com d-e +1
    ("CG303A", "sup_ud", "superior", {"ud": -1}, "vigente"),
    ("CG303A", "sup_ud_de", "superior", {"ud": -1, "de": 1}, "vigente"),
    # opção 4 APROVADA pelo Mike (21/11): u-d −1 + d-e +1 na faixa superior, aplicada a cada arquivo a partir da SUA vigente
    ("CG302A", "sup_ud_de", "superior", {"ud": -1, "de": 1}, "vigente"),
    ("CG304A", "sup_ud_de", "superior", {"ud": -1, "de": 1}, "vigente"),
    ("CG305A", "sup_ud_de", "superior", {"ud": -1, "de": 1}, "vigente"),
    ("CG306A", "sup_ud_de", "superior", {"ud": -1, "de": 1}, "vigente"),
    ("CG307A", "sup_ud_de", "superior", {"ud": -1, "de": 1}, "vigente"),
    ("CG308A", "sup_ud_de", "superior", {"ud": -1, "de": 1}, "vigente"),                 # alternativa de comparação para a ponte de "Visão" (+2 em vez de +1)
    # CG309A (21/11): correção completa sobre a V3 escolhida (CG309A_pt_manual.png, f2bebd85) em 2 passos — "Ayase" NÃO muda
    ("CG309A", "v5_passo1_inf", "inferior", {"sã": 1}, "vigente"),
    ("CG309A", "v5", "superior", {"ud": -1, "de": 1}, {"base": "_variantes_CG30x_espacamento/CG309A_v5_passo1_inf.png"}),
    # CG310A (21/11): sobre a candidata CG310A_pt_manual.png (md5 42637798) — P1 = correções estabelecidas; P2 = P1 + n-a +1 ("Kanako")
    ("CG310A", "p1_passo1_inf", "inferior", {"sã": 1}, "vigente"),
    ("CG310A", "p1", "superior", {"ud": -1, "de": 1}, {"base": "_variantes_CG30x_espacamento/CG310A_p1_passo1_inf.png"}),
    ("CG310A", "p2_passo1_inf", "inferior", {"sã": 1, "na": 1}, "vigente"),
    ("CG310A", "p2", "superior", {"ud": -1, "de": 1}, {"base": "_variantes_CG30x_espacamento/CG310A_p2_passo1_inf.png"}),
    # CG311A (21/11): sobre a composição manual-base CG311A_pt_manual.png (fundo v2, sombra 0,504/0,503) — P1 = padronizados;
    # P2 = P1 + S-e +1 (ponte de 3 px entre S e e); P3 = P2 + n-a +1
    ("CG311A", "p1_passo1_inf", "inferior", {"sã": 1}, "vigente"),
    ("CG311A", "p1", "superior", {"ud": -1, "de": 1}, {"base": "_variantes_CG30x_espacamento/CG311A_p1_passo1_inf.png"}),
    ("CG311A", "p2_passo1_inf", "inferior", {"sã": 1, "Se": 1}, "vigente"),
    ("CG311A", "p2", "superior", {"ud": -1, "de": 1}, {"base": "_variantes_CG30x_espacamento/CG311A_p2_passo1_inf.png"}),
    ("CG311A", "p3_passo1_inf", "inferior", {"sã": 1, "Se": 1, "na": 1}, "vigente"),
    ("CG311A", "p3", "superior", {"ud": -1, "de": 1}, {"base": "_variantes_CG30x_espacamento/CG311A_p3_passo1_inf.png"}),
    ("CG306A", "kern_Sa+1", "inferior", {"Sa": 1}),
    ("CG307A", "kern_lu-1", "inferior", {"lú": -1}),
]


def main():
    DEST.mkdir(parents=True, exist_ok=True); info = {}
    import imagens_pt
    from oreimo_core.scene_images import encode_to_gim
    from oreimo_core.vendor_gim.gim import gim2png
    fmt = imagens_pt._formatos((C.ROOT / "build/extraido/disco2_jp/RES.DAT").read_bytes(), {f"{n}.gim" for n in K})
    sel = sys.argv[1:]
    if sel and (DEST / "variantes.json").exists():
        info = json.load(open(DEST / "variantes.json"))
    for ent in VARIANTES:
        n, nome, faixa, extra = ent[:4]; vigente = len(ent) > 4 and ent[4] == "vigente"
        base_extra = ent[4]["base"] if len(ent) > 4 and isinstance(ent[4], dict) else None   # passo encadeado: base = saída anterior
        vigente = vigente or base_extra is not None
        if sel and f"{n}_{nome}" not in sel:
            continue
        apr_p = (C.OUT / "candidatas" / base_extra) if base_extra else C.OUT / "candidatas/_pt_CG30x" / (AU.APROV[n] if vigente else BASE_ANTIGA[n])
        apr = AU.rgba(apr_p).astype(int); B = AU.fundo(n).astype(int)
        js = json.load(open(C.TST / f"{n}_pt_manual.json")); Z = np.load(C.TST / f"{n}_pt_manual_glifos.npz")
        letras = AU.pos_vigentes(n, faixa) if vigente else js[faixa]["letras"]; texto = js[faixa]["texto"].replace(" ", "")
        add = [0] * len(letras); acum = 0; usados = []
        for i in range(1, len(letras)):
            par = letras[i - 1][0] + letras[i][0]
            if par in extra:
                acum += extra[par]; usados.append(par)
            add[i] = acum
        if faixa == "superior":                                   # alinhada à direita: o fim fica no lugar
            add = [a - acum for a in add]
        novas = [(c, x + d) for (c, x), d in zip(letras, add)]
        y_base = AU.BANDA[faixa][4]; oy = y_base - 15

        def compor(pos):
            W = np.zeros(apr.shape[:2])
            for c, xn in pos:
                g = Z[f"c{ord(c)}"]; n0 = int(np.where((g > 0.5).any(0))[0].min()); x0 = xn - n0
                sl = W[oy:oy + g.shape[0], x0:x0 + g.shape[1]]; W[oy:oy + g.shape[0], x0:x0 + g.shape[1]] = 1 - (1 - sl) * (1 - g)
            return W
        Wv, Wn = compor(letras), compor(novas); k = K[n][0 if faixa == "superior" else 1]
        def pegada(W):
            s = np.zeros_like(W); s[1:, 1:] = W[:-1, :-1]; return (W > 0.002) | (s > 0.002)
        # região redesenhada: pegada antiga ∪ nova das letras que mudaram de lugar (e vizinhas, por causa da sombra)
        mud = [i for i, d in enumerate(add) if d != 0]
        xs = [x for i in mud for x in (letras[i][1], novas[i][1])]
        x0r, x1r = min(xs) - 3, max(xs) + 14
        reg = np.zeros(apr.shape[:2], bool); reg[AU.BANDA[faixa][0]:AU.BANDA[faixa][1], x0r:x1r] = True
        reg &= (pegada(Wv) | pegada(Wn))
        s = np.zeros_like(Wn); s[1:, 1:] = k * Wn[:-1, :-1]; sv = np.zeros_like(Wv); sv[1:, 1:] = k * Wv[:-1, :-1]
        reg &= ~((np.abs(Wn - Wv) < 1e-9) & (np.abs(s - sv) < 1e-9))     # pixel com o mesmo desenho de antes: fica o da aprovada
        novo = B[..., :3] * ((1 - s) * (1 - Wn))[..., None] + 255 * Wn[..., None]
        pal = np.unique(apr.reshape(-1, 4), axis=0); out = apr.copy(); q = []
        for y, x in zip(*np.where(reg)):
            alvo = np.r_[novo[y, x], apr[y, x, 3]]; cand = pal[pal[:, 3] == apr[y, x, 3]]
            c = cand[int(np.abs(cand - alvo).max(1).argmin())]; out[y, x] = c; q.append(float(np.abs(c[:3] - novo[y, x]).max()))
        p = DEST / f"{n}_{nome}.png"; Image.fromarray(out.astype(np.uint8), "RGBA").save(p)
        gim, aviso = encode_to_gim(p.read_bytes(), fmt[f"{n}.gim"])
        with gim2png(gim, SimpleNamespace(verbose=False)) as dec:
            dd = np.array(dec.convert("RGBA")).astype(int)
        alt = (out != apr).any(-1); ys, xs_ = np.where(alt)
        info[f"{n}_{nome}"] = dict(aprovada=apr_p.name, base_posicoes="vigente" if vigente else "composição original", faixa=faixa, pares_alterados={p_: extra[p_] for p_ in usados}, letras_novas=novas,
                                   px_alterados=int(alt.sum()), regiao_alterada=[int(xs_.min()), int(ys.min()), int(xs_.max()), int(ys.max())] if alt.any() else None,
                                   fora_da_regiao_igual_a_aprovada=bool((out[~reg] == apr[~reg]).all()), cores=int(len(np.unique(out.reshape(-1, 4), axis=0))),
                                   quantizacao_max=round(max(q), 1), quantizacao_media=round(float(np.mean(q)), 2), ciclo_gim_px=int((dd != out).any(-1).sum()),
                                   aviso_gim=bool(aviso), md5=hashlib.md5(p.read_bytes()).hexdigest())
        print(n, nome, {k_: v for k_, v in info[f"{n}_{nome}"].items() if k_ not in ("letras_novas",)})
    json.dump(info, open(DEST / "variantes.json", "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
