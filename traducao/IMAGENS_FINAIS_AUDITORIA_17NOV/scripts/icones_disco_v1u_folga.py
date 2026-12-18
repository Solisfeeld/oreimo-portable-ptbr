#!/usr/bin/env python3
"""Círculos 'Disco' dos 6 ícones 144×80 — V1U com FOLGA de 1 px da borda ('V1UF'), 22/11 (pedido do Mike: o D tocava a borda).
Parte da V1U (mesma matriz 3×10 = palavra da V1 do D1; nenhuma letra alterada). Só a POSIÇÃO muda.
Medição (todas as posições inteiras da mesma matriz): na linha da V1U nenhuma coluna dá folga ortogonal — em x131 o D toca a borda à
esquerda (D1 0,32; D2 INSDIR 0,26/0,27), em x132 o 'o' toca à direita; o interior tem 12 px nas linhas da altura de x e 11 px na linha do
topo do D. Descendo 1 linha (palavra logo acima do número), x131 dá folga ortogonal ≥ 1 px de TODA a tinta nos 6 ícones.
Regra: linha = topo do número − 3 (as 3 linhas da palavra terminam logo acima do número); coluna = posições sem contato ortogonal → menor
contato diagonal → mais perto do centro (resultado: x131 nos 6). A linha que antes separava palavra e número (antisserrilhado JP) passa a
receber a última linha da palavra; as linhas do número em diante = base intacta.
Base = ícone FINAL aprovado; região regravada = linhas da V1U + linhas da nova posição, só no interior do círculo.
Saída: candidatas/_ICONES_DISCO_V1UF/ (candidata; nada promovido)."""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import icones_disco_v1_unificado as U  # noqa: E402

SAI = U.OUT / "candidatas/_ICONES_DISCO_V1UF"


def vizinhos(t, diag):
    vz = np.zeros_like(t)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if (dx == 0 and dy == 0) or (not diag and dx and dy):
                continue
            vz |= np.roll(np.roll(t, dy, 0), dx, 1)
    return vz


def contatos(W, inter, wb):
    t = W > 0.1; o4 = vizinhos(t, False) & ~inter; o8 = vizinhos(t, True) & ~inter & ~o4
    f = lambda m: [dict(x=int(x), y=int(y), cobertura=round(float(wb[y, x]), 2)) for y, x in zip(*np.where(m))]  # noqa: E731
    return f(o4), f(o8)


def distancia_D(W, inter, x0, y0):
    """distância (Chebyshev e ortogonal) da tinta do D (2 colunas da matriz) ao pixel de borda/fora mais próximo"""
    yy, xx = np.where(~inter); res = {}
    pts = [(x0 + c, y0 + r) for r in range(3) for c in range(2) if W[y0 + r, x0 + c] > 0.1]
    sel = (np.abs(yy[:, None] - np.array([p[1] for p in pts])) <= 4) & (np.abs(xx[:, None] - np.array([p[0] for p in pts])) <= 4)
    yy, xx = yy[sel.any(1)], xx[sel.any(1)]
    cheb = min(max(abs(x - px), abs(y - py)) for px, py in pts for x, y in zip(xx, yy)) - 1
    manh = min(abs(x - px) + abs(y - py) for px, py in pts for x, y in zip(xx, yy)) - 1
    res.update(px_livres_diagonal=int(cheb), px_livres_ortogonal=int(manh)); return res


def main():
    SAI.mkdir(exist_ok=True); occ = U.ocorrencias(); R, M, _ = U.matriz(False); h, w = M.shape
    v1u = json.load(open(U.SAI / "v1u.json"))["icones"]; res = dict(matriz=M.round(4).tolist(), origem="V1U (candidatas/_ICONES_DISCO_V1U)", icones={})
    for k in occ:
        info = R[k]; cc = np.array(info["cor_circulo"], float); disco, inter, cx, cy = U.geom(k, occ)
        base = np.array(Image.open(U.FIN / f"{k}_FINAL_APROVADO_22nov.png").convert("RGB")); wb = U.cob(base.astype(float), cc)
        ntop = v1u[k]["topo_numero"]; y0 = ntop - h; yv = v1u[k]["palavra"]["y"][0]
        opc = []
        for xx in range(int(cx) - 8, int(cx) - 1):
            Wt = np.zeros(wb.shape); Wt[y0:y0 + h, xx:xx + w] = M
            if ((Wt > 0.004) & ~inter).any():
                continue
            o4, o8 = contatos(Wt, inter, wb)
            if o4:
                continue
            opc.append((max([c["cobertura"] for c in o8], default=0.0), abs(xx + (w - 1) / 2 - cx), xx))
        assert opc, f"{k}: nenhuma posição com folga ortogonal"
        opc.sort(); x0 = min((o_ for o_ in opc if o_[0] - opc[0][0] < 0.05), key=lambda o_: o_[1])[2]
        W = np.zeros(wb.shape); W[y0:y0 + h, x0:x0 + w] = M
        reg = np.zeros(wb.shape, bool); reg[yv:y0 + h] = inter[yv:y0 + h]            # linhas da V1U + nova posição (interior)
        assert not (W > 0.004)[~reg].any() and y0 + h == ntop
        alvo = wb.copy(); alvo[reg] = W[reg]; mud = reg & (np.abs(alvo - wb) > 1 / 255)
        o = base.copy(); o[mud] = np.clip(np.round(cc + alvo[mud][:, None] * (255 - cc)), 0, 255).astype(np.uint8)
        dif = (o.astype(int) != base.astype(int)).any(-1); o4, o8 = contatos(W, inter, wb)
        rec = U.cob(o.astype(float), cc)[y0:y0 + h, x0:x0 + w]
        p = SAI / f"{k}_Disco_V1UF_22nov.png"
        if p.exists():
            assert np.array_equal(np.array(Image.open(p).convert("RGB")), o), f"{p} já existe com outro conteúdo"
        else:
            Image.fromarray(o, "RGB").save(p)
        res["icones"][k] = dict(arquivo=str(p.relative_to(U.OUT)), md5=hashlib.md5(p.read_bytes()).hexdigest(), sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
                                palavra=dict(x=[x0, x0 + w - 1], y=[y0, y0 + h - 1]), palavra_V1U=v1u[k]["palavra"], topo_numero=ntop,
                                opcoes=[dict(x=o_[2], diag_max=o_[0], desvio_centro=round(o_[1], 2)) for o_ in opc], centro_palavra_menos_cx=round(x0 + (w - 1) / 2 - cx, 2),
                                contato_ortogonal=o4, contato_so_diagonal=o8, folga_D=distancia_D(W, inter, x0, y0),
                                px_alterados_vs_V1=int(dif.sum()), fora_da_regiao=int((dif & ~reg).sum()),
                                linhas_numero_intactas=bool(np.array_equal(o[ntop:], base[ntop:])), erro_max_matriz=round(float(np.abs(rec - M).max()), 4), destinos=occ[k][5])
        r = res["icones"][k]; print(k, r["palavra"], "orto", o4, "diag", o8, "folga_D", r["folga_D"], "px", r["px_alterados_vs_V1"], "num_ok", r["linhas_numero_intactas"], r["md5"])
    json.dump(res, open(SAI / "v1uf.json", "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
