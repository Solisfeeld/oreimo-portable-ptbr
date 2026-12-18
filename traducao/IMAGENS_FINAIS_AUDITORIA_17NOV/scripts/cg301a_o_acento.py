#!/usr/bin/env python3
"""CG301A — "ó" PELA REGRA DE FIDELIDADE (Mike, 21/11): o corpo "o" EXISTE no inglês original → cópia EXATA do "o" inglês; só o
ACENTO (ausente no inglês) vem da imagem de referência PT. Só estudo.
Defeito atual: o "ó" da prévia veio INTEIRO da referência (corpo de outra fonte, ~1 px mais largo, lados 6,27 px × 6,0 do inglês)
— viola a regra 2.1 ("letra que já existe no inglês = cópia do inglês").
Montagem (0 pixel desenhado à mão):
  * corpo = "o" de "Another" (textura x 129–145, y 115–140), byte a byte — o mais limpo dos três (os de "Story" e "route" trazem
    resíduo do t / r vizinhos nas colunas de borda);
  * acento = as linhas 117–121 do "ó" extraído da referência (contorno 0,5), SEM reamostrar de novo: só deslocado por um número
    inteiro de colunas;
  * posição do acento: na referência, o centro (ponderado pela cobertura) do acento fica +0,76 px à direita do centro do corpo.
    Sobre o "o" inglês isso pede deslocamento de −1,73 px → V1 = −2 px (erro 0,27) · V2 = −1 px (erro 0,73). Nenhuma escolhida;
  * vertical: a da referência (linhas 117–121; a métrica vertical da referência coincide com a do original).
Espaçamento: SÓ os pares t-ó e ó-r são medidos de novo (o corpo mudou de largura), pelo mesmo critério (vão efetivo mais perto de
"to" 3,21 / "or" 2,97 do inglês); o resto da frase só desliza em bloco. Saídas: o_acento.npz / o_acento.json
  build/venv/bin/python cg301a_o_acento.py
"""
import json, sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import cg301a_glifos as G  # noqa: E402
import cg301a_composicao_teste as K  # noqa: E402
import cg301a_composicao_ref as CR  # noqa: E402

O_EN = (129, 145)
LIN_ACENTO = (117, 121)


def cx(m):
    ys, xs = np.nonzero(m > 0.02); w = m[ys, xs]; return float((xs * w).sum() / w.sum())


def montar(desloc):
    W = G.original_w(); o = W[115:141, O_EN[0]:O_EN[1] + 1].copy()
    ref = np.load(G.DEST / "glifos_referencia_contorno.npz")["c243_1"]
    ac = np.zeros_like(ref); ac[LIN_ACENTO[0] - 115:LIN_ACENTO[1] - 115 + 1] = ref[LIN_ACENTO[0] - 115:LIN_ACENTO[1] - 115 + 1]
    g = o.copy(); fonte = np.full(g.shape, ".", dtype="<U1"); fonte[g > 0.02] = "o"
    for y, x in zip(*np.nonzero(ac > 0.02)):
        xx = x + desloc
        assert 0 <= xx < g.shape[1] and g[y, xx] < 0.02, "acento não pode cair sobre o corpo"
        g[y, xx] = ac[y, x]; fonte[y, xx] = "R"
    return g, fonte


def main():
    ref = np.load(G.DEST / "glifos_referencia_contorno.npz")["c243_1"]; ac = ref.copy(); ac[122 - 115:] = 0; corpo = ref.copy(); corpo[:122 - 115] = 0
    W = G.original_w(); o = W[115:141, O_EN[0]:O_EN[1] + 1]
    alvo = cx(o) + (cx(ac) - cx(corpo)); ideal = alvo - cx(ac)
    comp = json.load(open(G.DEST / "composicao_ref.json")); pos = comp["posicoes"]
    en = K.glifos(); t, r = en["t"], en["r"]
    out = dict(desloc_ref=round(cx(ac) - cx(corpo), 3), desloc_ideal=round(ideal, 3), variantes={})
    npz = {}
    for nome, d in (("V1", -2), ("V2", -1)):
        g, fonte = montar(d); npz[nome] = g; npz[nome + "_fonte"] = fonte
        # pares locais
        pares = {}
        for par, a, b, ref_par in (("tó", t, g, "to"), ("ór", g, r, "or")):
            alvo_ef = K.REF[par][1]; op = [(abs(K.efetivo(a, b, v)[0] - alvo_ef), v, K.efetivo(a, b, v)[0], K.efetivo(a, b, v)[1]) for v in range(0, 5)]
            _, v, e, c = min(op); pares[par] = dict(vao_nucleo=v, efetivo=e, contato=c, ref=ref_par, ref_efetivo=alvo_ef, opcoes={o_[1]: o_[2] for o_ in op})
        i_o = [i for i, p in enumerate(pos) if p[0] == "ó"][0]; t_fim = pos[i_o - 1][2]
        n0, n1 = [int(x) for x in np.where((g > 0.5).any(0))[0][[0, -1]]]
        x_o = t_fim + 1 + pares["tó"]["vao_nucleo"]; x_o_fim = x_o + (n1 - n0); x_r = x_o_fim + 1 + pares["ór"]["vao_nucleo"]
        delta = x_r - pos[i_o + 1][1]
        novas = [list(p) for p in pos]; novas[i_o] = ["ó", x_o, x_o_fim]
        for k in range(i_o + 1, len(novas)):
            novas[k][1] += delta; novas[k][2] += delta
        out["variantes"][nome] = dict(desloc_acento=d, erro_acento=round(d - ideal, 3), pares=pares, posicoes=novas, deslize_resto=delta,
                                      largura_frase=novas[-1][2] - novas[0][1] + 1, largura_antes=comp["largura"], centro_acento_menos_corpo=round(cx(g * (fonte == "R")) - cx(g * (fonte == "o")), 3),
                                      pixels_desenhados_a_mao=0, corpo_identico_ao_ingles=bool(np.array_equal(g * (fonte == "o"), o)))
        print(nome, {k: v for k, v in out["variantes"][nome].items() if k != "posicoes"})
    np.savez(G.DEST / "o_acento.npz", atual=ref, **npz)
    json.dump(out, open(G.DEST / "o_acento.json", "w"), indent=1, ensure_ascii=False, default=float)


if __name__ == "__main__":
    main()
