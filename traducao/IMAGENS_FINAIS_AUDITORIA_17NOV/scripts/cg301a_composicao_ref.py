#!/usr/bin/env python3
"""CG301A — 1ª COMPOSIÇÃO EXPERIMENTAL de "⚠ História Alternativa" com GLIFOS EXTRAÍDOS (21/11). Só estudo; nada promovido.
Prioridade das fontes (regra do Mike, 21/11):
  1º inglês original do CG301A — A, i, t, r, e, n: pixels reais (cg301a_glifos_autenticos.py: recortes exatos, vizinhos limpos);
  2º imagem de referência PT — H, s, ó, a, l, v: extraídos por cg301a_glifos_referencia.py (modo CONTORNO; o modo DIRETA fica só
     para comparação) — a referência é redesenho a ~4,144×, então "copiar" = integrar por área na grade da textura;
  3º ajustes manuais localizados: NENHUM nesta prévia (0 pixels editados).
Letra repetida = um único glifo reutilizado (a ×4, i ×3, t ×3, r ×2): a ocorrência da referência escolhida é a MAIS PARECIDA com a
média das ocorrências (a menos afetada por compressão/fase).
Kerning: para cada par, o vão entre núcleos (0–4 px) cujo VÃO EFETIVO fica mais perto do par inglês de mesma geometria
(cg301a_composicao_teste.REF); espaço entre palavras = o mais perto do "r␣S" original (7,62). Texto começa em x 89 (como "Another").
Também mede o espaçamento DA PRÓPRIA REFERÊNCIA (posições x da imagem ÷ 4,144) para comparação.
Validação do método: as letras que existem nas duas fontes (A, i, t, r, e, n) são extraídas da referência e comparadas com as originais.
Saídas (candidatas/_testes_CG30x/cg301a_glifos/): composicao_ref_maiuscula.npy, composicao_ref.json
  build/venv/bin/python cg301a_glifos_referencia.py && build/venv/bin/python cg301a_composicao_ref.py
"""
import json, sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import cg301a_glifos as G  # noqa: E402
import cg301a_composicao_teste as K  # noqa: E402
import cg301a_metricas as M  # noqa: E402

TEXTO = "História Alternativa"
DO_INGLES = set("Aitren")
DA_REFERENCIA = set("Hsóalv")


APROVADOS = Path(__file__).resolve().parent.parent / "candidatas/_pt_CG30x/CG301A_glifos_aprovados"


def aprovados():
    """glifos APROVADOS individualmente pelo Mike (<letra>_APROVADO_*.npy). Só entram no DESENHO: o kerning continua calculado com
    os glifos-base, para uma correção de acabamento (ex.: bicos do s, 21/11) não mexer no espaçamento"""
    out = {}; nomes = {"o_agudo": "ó"}
    for p in sorted(APROVADOS.glob("*_APROVADO_*.npy")):
        c = p.name.split("_APROVADO_")[0]; out[nomes.get(c, c)] = (np.load(p), p.name)
    return out


def posicoes_congeladas():
    """posições aprovadas/vigentes CONGELADAS (espacamentos_APROVADOS_*.json, a mais recente) — nada é recalculado (Mike, 21/11)"""
    arqs = sorted(APROVADOS.glob("espacamentos_APROVADOS_*.json"))
    return (json.load(open(arqs[-1]))["posicoes_nucleo"], arqs[-1].name) if arqs else (None, None)


def carregar(modo="contorno"):
    Z = np.load(G.DEST / f"glifos_referencia_{modo}.npz"); info = json.load(open(G.DEST / f"glifos_referencia_{modo}.json"))
    occ = {}
    for k in Z.files:
        cod, n = k[1:].split("_"); occ.setdefault(chr(int(cod)), []).append((int(n), Z[k]))
    return occ, {d["glifo"]: d for d in info}


def alinhar(a, b):
    """põe a e b na mesma largura com os núcleos alinhados pela borda esquerda"""
    na, nb = np.where((a > 0.5).any(0))[0].min(), np.where((b > 0.5).any(0))[0].min()
    L = max(a.shape[1] - na, b.shape[1] - nb) + 2; A = np.zeros((26, L)); B = np.zeros((26, L))
    A[:, 1:1 + a.shape[1] - na] = a[:, na:]; B[:, 1:1 + b.shape[1] - nb] = b[:, nb:]; return A, B


def tela(g, L=32):
    """glifo numa tela fixa, borda esquerda do núcleo na coluna 2 (para comparar ocorrências da mesma letra)"""
    n0 = np.where((g > 0.5).any(0))[0].min(); T = np.zeros((26, L)); T[:, 2:2 + g.shape[1] - n0] = g[:, n0:]; return T


def melhor_desloc(a, b):
    """menor diferença média entre a e b com deslocamento horizontal de −1…+1 px (as fontes não têm a mesma origem)"""
    A, B = alinhar(a, b); best = None
    for d in (-1, 0, 1):
        Bs = np.roll(B, d, axis=1); e = float(np.abs(A - Bs).mean())
        if best is None or e < best[0]:
            best = (e, d, Bs)
    e, d, Bs = best
    ia, ib = A > 0.5, Bs > 0.5
    return dict(dif_media=round(e, 4), desloc=d, iou_nucleo=round(float((ia & ib).sum() / max(1, (ia | ib).sum())), 3),
                tinta_a=round(float(A.sum()), 1), tinta_b=round(float(Bs.sum()), 1))


def escolher(occ):
    escolha = {}
    for c, lst in occ.items():
        if len(lst) == 1:
            escolha[c] = dict(n=lst[0][0], g=lst[0][1], desvios={lst[0][0]: 0.0}); continue
        al = {n: tela(g) for n, g in lst}; media = np.mean(list(al.values()), 0)
        desv = {n: round(float(np.abs(a - media).mean()), 4) for n, a in al.items()}
        n_best = min(desv, key=desv.get); escolha[c] = dict(n=n_best, g=dict(lst)[n_best], desvios=desv)
    return escolha


def deslocamentos_verticais():
    """ajustes ópticos verticais APROVADOS por ocorrência (deslocamentos_verticais_APROVADOS_*.json): {índice: dy}; dy < 0 = para cima"""
    arqs = sorted(APROVADOS.glob("deslocamentos_verticais_APROVADOS_*.json"))
    if not arqs:
        return {}, None
    return {d["indice"]: d["dy"] for d in json.load(open(arqs[-1]))["deslocamentos"]}, arqs[-1].name


def mover(m, dy):
    out = np.zeros_like(m)
    if dy < 0:
        assert not (m[:-dy] > 0).any(); out[:dy] = m[-dy:]
    elif dy > 0:
        assert not (m[len(m) - dy:] > 0).any(); out[dy:] = m[:len(m) - dy]
    else:
        out = m.copy()
    return out


def desenhar(g, pos, dys=None):
    """desenha cada glifo com o início do núcleo na posição fixada pela composição (+ deslocamento vertical aprovado da ocorrência)"""
    W = np.zeros((26, 560)); dys = dys or {}
    for k, (c, xn, _) in enumerate(pos):
        n0 = int(np.where((g[c] > 0.5).any(0))[0].min()); x0 = xn - n0; m = mover(g[c], dys.get(k, 0))
        sl = W[:, x0:x0 + m.shape[1]]; W[:, x0:x0 + m.shape[1]] = 1 - (1 - sl) * (1 - m)
    return W


def espaco_ref(info):
    """espaçamento da própria referência: vãos entre as caixas de núcleo (alta resolução, w > 0,5) ÷ 4,144"""
    ordem = sorted(info.values(), key=lambda d: d["x_ref"][0]); out = []
    for a, b in zip(ordem, ordem[1:]):
        out.append(dict(par=a["glifo"][0] + b["glifo"][0], vao_ref_tex=round((b["x_ref"][0] - a["x_ref"][1] - 1) / (132.6 / 32), 2)))
    return out


def main():
    occ, info = carregar("contorno"); esc = escolher(occ)
    en = K.glifos()                                                   # glifos autênticos do inglês (A, i, t, r, e, n …)
    g = {c: en[c] for c in DO_INGLES}; g.update({c: esc[c]["g"] for c in DA_REFERENCIA})
    validacao = {c: melhor_desloc(en[c], esc[c]["g"]) | dict(medidas_en=M.medir(en[c], "EN " + c), medidas_ref=M.medir(esc[c]["g"], "REF " + c))
                 for c in DO_INGLES}
    K.MANUAL = {}                                                     # nada de decisões manuais herdadas dos glifos antigos
    tab = K.kerning(g, TEXTO); _, pos = K.compor(g, TEXTO)
    pos_c, arq_pos = posicoes_congeladas()
    if pos_c is not None:
        pos = [tuple(p) for p in pos_c]
    apr = aprovados(); g_desenho = dict(g); g_desenho.update({c: m for c, (m, _) in apr.items()})
    dys, arq_dy = deslocamentos_verticais()
    W = desenhar(g_desenho, pos, dys)
    v_esp, e_esp = K.espaco(g, "a", "A")
    np.save(G.DEST / "composicao_ref_maiuscula.npy", W)
    out = dict(texto=TEXTO, fontes={c: ("inglês original do CG301A" if c in DO_INGLES else f"referência PT, ocorrência {esc[c]['n']} (desvios {esc[c]['desvios']})")
                                     for c in sorted(set(TEXTO) - {" "})},
               pares=tab, espaco=dict(vao_nucleo=v_esp, efetivo=e_esp, ref_original=K.ESPACO_REF), posicoes=pos,
               x_inicio=pos[0][1], x_fim=pos[-1][2], largura=pos[-1][2] - pos[0][1] + 1,
               espacamento_da_referencia=espaco_ref(info),
               validacao_letras_comuns={c: {k: v for k, v in d.items() if not k.startswith("medidas")} for c, d in validacao.items()},
               glifos_aprovados_no_desenho={c: n for c, (_, n) in apr.items()}, posicoes_congeladas_de=arq_pos, deslocamentos_verticais_de=arq_dy, deslocamentos_verticais={int(k): v for k, v in dys.items()},
               medidas_glifos={c: M.medir(g_desenho[c], c) for c in g_desenho})
    json.dump(out, open(G.DEST / "composicao_ref.json", "w"), indent=1, ensure_ascii=False, default=lambda o: o.tolist() if hasattr(o, "tolist") else int(o))
    print(TEXTO, "x", pos[0][1], "–", pos[-1][2], "largura", out["largura"], "| espaço a␣A", v_esp, e_esp)
    for t in tab:
        print(f"   {t['par']}: núcleo {t['vao_nucleo']} → efetivo {t['efetivo']} (ref {t['ref']} {t['ref_efetivo']}) contato {t['contato_borda']} · opções {t['opcoes']}")
    print("escolha das ocorrências:", {c: (d["n"], d["desvios"]) for c, d in esc.items() if len(d["desvios"]) > 1})
    print("validação (letra EN × mesma letra extraída da referência):")
    for c, d in validacao.items():
        print(f"   {c}: dif. média {d['dif_media']} · IoU núcleo {d['iou_nucleo']} · tinta EN {d['tinta_a']} × REF {d['tinta_b']} · núcleo EN {d['medidas_en']['largura_nucleo']} × REF {d['medidas_ref']['largura_nucleo']}"
              f" · y EN {d['medidas_en']['topo']}–{d['medidas_en']['base']} × REF {d['medidas_ref']['topo']}–{d['medidas_ref']['base']} · haste y131 EN {d['medidas_en']['hastes_y131']} × REF {d['medidas_ref']['hastes_y131']}")
    print("espaçamento da referência:", [(d["par"], d["vao_ref_tex"]) for d in out["espacamento_da_referencia"]])


if __name__ == "__main__":
    main()
