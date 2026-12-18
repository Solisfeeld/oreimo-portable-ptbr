#!/usr/bin/env python3
"""ESTUDO ISOLADO DE MAIÚSCULAS (auditoria de capitalização, 21/11) — NÃO é variante, NÃO é candidata, nada é promovido.
Parte da imagem APROVADA VIGENTE e troca UMA letra minúscula pela maiúscula AUTÊNTICA da mesma composição JP do disco:
  * CG302A inferior: "História alternativa" → "História Alternativa"  (A = "A" de "Another", máscara AS, mesmo processo dos demais glifos)
  * CG302A superior: "Mudança de perspectiva" → "Mudança de Perspectiva" (P = o "P" de "Perspective" já gravado no glifo-base aprovado)
  * CG302A ambas (para ver o cartão inteiro)
Regras de colocação = as do próprio pipeline aprovado (cg302a_pt.compor):
  * espaço entre palavras: vão VISUAL de 5 px (tinta > 0,15), como "g␣P" / "r␣S" do original;
  * par novo após a maiúscula: o vão de núcleo do par ORIGINAL análogo ("An" = 1 em "Another"; "Pe" = 1 em "Perspective");
  * todos os demais pares e ajustes aprovados (ia +1, na +1, u-d −1, d-e +1 …) ficam intactos: as letras seguintes só se deslocam em bloco.
  * inferior alinhada à esquerda (x 321 fixo); superior alinhada à direita (fim em x 249 fixo → o começo anda para a esquerda).
Desenho = o do cg30x_variantes_espacamento.py: fundo limpo aprovado, sombra K do arquivo, só a região das letras que mudaram é
redesenhada, cada pixel novo na cor mais próxima da PALETA DA PRÓPRIA APROVADA (mesmo alfa); fora da região = aprovada byte a byte.
Saída: candidatas/_testes_CG30x/maiusculas/<CG>_estudo_<nome>.png + estudo.json (+ ciclo PNG→GIM→PNG)
  build/venv/bin/python cg30x_estudo_maiusculas.py
"""
import hashlib, json, sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import auditoria_espacamento_cg30x as AU  # noqa: E402
import cg30x_variantes_espacamento as V  # noqa: E402
import cg302a_pt as Q  # noqa: E402

DEST = C.TST / "maiusculas"
VAO_ORIG = {"Al": ("An", 1), "Pe": ("Pe", 1)}       # par novo → (par original análogo, vão de núcleo medido na máscara JP)


def glifo_A():
    Q.ORIGEM["A"] = ("AS", 0); G = Q.glifos_jp(); return G


def colunas(g):
    nuc = np.where((g > 0.5).any(0))[0]; leve = np.where((g > 0.15).any(0))[0]
    return int(nuc.min()), int(nuc.max()), int(leve.min()), int(leve.max())


def trocar(letras, Z, faixa, idx, nova):
    """troca letras[idx] (1ª letra da 2ª palavra) pela maiúscula 'nova'; devolve novas posições + detalhes"""
    pc, px = letras[idx - 1]; n0, n1, l0, l1 = colunas(Z[pc]); fim_leve = px - n0 + l1
    a0, a1, b0, _ = colunas(Z[nova]); x_nova = fim_leve + 1 + 5 + (a0 - b0)
    seg_c, seg_x = letras[idx + 1]; par = nova + seg_c; ref, vao = VAO_ORIG[par]
    x_seg = x_nova + (a1 - a0) + 1 + vao; d = x_seg - seg_x
    novas = [list(l) for l in letras]; novas[idx] = [nova, x_nova]
    for i in range(idx + 1, len(novas)):
        novas[i][1] += d
    if faixa == "superior":                               # alinhada à direita: o fim volta para o lugar
        novas = [[c, x - d] for c, x in novas]
    det = dict(letra_antiga=letras[idx], letra_nova=novas[idx], par_novo=par, par_ref=ref, vao_par=vao, deslocamento_bloco=d,
               x_inicio_antigo=letras[0][1], x_inicio_novo=novas[0][1], x_fim_antigo=letras[-1][1], x_fim_novo=novas[-1][1])
    return novas, det


def desenhar(apr, B, Z, faixa, letras, novas, k):
    y_base = AU.BANDA[faixa][4]; oy = y_base - 15

    def compor(pos):
        W = np.zeros(apr.shape[:2])
        for c, xn in pos:
            g = Z[c]; n0 = int(np.where((g > 0.5).any(0))[0].min()); x0 = xn - n0
            sl = W[oy:oy + g.shape[0], x0:x0 + g.shape[1]]; W[oy:oy + g.shape[0], x0:x0 + g.shape[1]] = 1 - (1 - sl) * (1 - g)
        return W

    def pegada(W):
        s = np.zeros_like(W); s[1:, 1:] = W[:-1, :-1]; return (W > 0.002) | (s > 0.002)
    Wv, Wn = compor(letras), compor(novas)
    mud = [i for i, (a, b) in enumerate(zip(letras, novas)) if list(a) != list(b)]
    xs = [x for i in mud for x in (letras[i][1], novas[i][1])]; x0r, x1r = min(xs) - 3, max(xs) + 16
    reg = np.zeros(apr.shape[:2], bool); reg[AU.BANDA[faixa][0]:AU.BANDA[faixa][1], x0r:x1r] = True
    reg &= (pegada(Wv) | pegada(Wn))
    s = np.zeros_like(Wn); s[1:, 1:] = k * Wn[:-1, :-1]; sv = np.zeros_like(Wv); sv[1:, 1:] = k * Wv[:-1, :-1]
    reg &= ~((np.abs(Wn - Wv) < 1e-9) & (np.abs(s - sv) < 1e-9))
    novo = B[..., :3] * ((1 - s) * (1 - Wn))[..., None] + 255 * Wn[..., None]
    pal = np.unique(apr.reshape(-1, 4), axis=0); out = apr.copy(); q = []
    for y, x in zip(*np.where(reg)):
        alvo = np.r_[novo[y, x], apr[y, x, 3]]; cand = pal[pal[:, 3] == apr[y, x, 3]]
        c = cand[int(np.abs(cand - alvo).max(1).argmin())]; out[y, x] = c; q.append(float(np.abs(c[:3] - novo[y, x]).max()))
    return out, reg, q, Wv, Wn


def main():
    DEST.mkdir(parents=True, exist_ok=True)
    import imagens_pt
    from oreimo_core.scene_images import encode_to_gim
    from oreimo_core.vendor_gim.gim import gim2png
    fmt = imagens_pt._formatos((C.ROOT / "build/extraido/disco2_jp/RES.DAT").read_bytes(), {"CG302A.gim"})
    n = "CG302A"; apr0 = AU.rgba(C.OUT / "candidatas/_pt_CG30x" / AU.APROV[n]).astype(int); B = AU.fundo(n).astype(int)
    Zf = np.load(C.TST / f"{n}_pt_manual_glifos.npz"); Z = {chr(int(k[1:])): Zf[k] for k in Zf.files}
    G = glifo_A(); Z["A"] = G["A"]["w"]
    # conferência: o "a" e o "P" do pipeline reproduzem EXATAMENTE os glifos gravados na aprovação (mesma origem do "A")
    conf = {c: bool(np.array_equal(G[c]["w"], Z[c])) for c in ("a", "P", "e", "n")}
    info = dict(conferencia_pipeline_glifos=conf, fonte_A=G["A"]["fonte"])
    casos = [("inf_Alternativa", [("inferior", 8, "A")]), ("sup_Perspectiva", [("superior", 9, "P")]),
             ("ambas", [("inferior", 8, "A"), ("superior", 9, "P")])]
    for nome, trocas in casos:
        out = apr0.copy(); det = {}; regs = np.zeros(apr0.shape[:2], bool); qs = []
        for faixa, idx, nova in trocas:
            letras = AU.pos_vigentes(n, faixa); novas, d = trocar(letras, Z, faixa, idx, nova)
            out, reg, q, Wv, Wn = desenhar(out, B, Z, faixa, letras, novas, V.K[n][0 if faixa == "superior" else 1])
            regs |= reg; qs += q
            tin_v = np.where((Wv > 0.15).any(0))[0]; tin_n = np.where((Wn > 0.15).any(0))[0]
            d.update(tinta_x_antiga=[int(tin_v.min()), int(tin_v.max())], tinta_x_nova=[int(tin_n.min()), int(tin_n.max())],
                     comprimento_antigo=int(tin_v.max() - tin_v.min() + 1), comprimento_novo=int(tin_n.max() - tin_n.min() + 1),
                     letras_novas=novas)
            det[faixa] = d
        p = DEST / f"{n}_estudo_{nome}.png"; Image.fromarray(out.astype(np.uint8), "RGBA").save(p)
        gim, aviso = encode_to_gim(p.read_bytes(), fmt[f"{n}.gim"])
        with gim2png(gim, SimpleNamespace(verbose=False)) as dec:
            dd = np.array(dec.convert("RGBA")).astype(int)
        alt = (out != apr0).any(-1); ys, xs = np.where(alt)
        info[nome] = dict(aprovada=AU.APROV[n], trocas=det, px_alterados=int(alt.sum()),
                          regiao_alterada=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
                          fora_da_regiao_igual_a_aprovada=bool((out[~regs] == apr0[~regs]).all()),
                          cores=int(len(np.unique(out.reshape(-1, 4), axis=0))), cores_aprovada=int(len(np.unique(apr0.reshape(-1, 4), axis=0))),
                          cores_fora_da_paleta_aprovada=int(len({tuple(c) for c in out.reshape(-1, 4)} - {tuple(c) for c in apr0.reshape(-1, 4)})),
                          quantizacao_max=round(max(qs), 1), quantizacao_media=round(float(np.mean(qs)), 2),
                          ciclo_gim_px=int((dd != out).any(-1).sum()), aviso_gim=bool(aviso), md5=hashlib.md5(p.read_bytes()).hexdigest())
        print(nome, {k: v for k, v in info[nome].items() if k != "trocas"})
        for f, d in det.items():
            print("  ", f, {k: v for k, v in d.items() if k != "letras_novas"})
    print("conferência dos glifos do pipeline:", conf)
    json.dump(info, open(DEST / "estudo.json", "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
