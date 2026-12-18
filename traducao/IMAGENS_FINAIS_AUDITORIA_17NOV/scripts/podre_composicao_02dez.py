#!/usr/bin/env python3
"""ORN149 PODRE — TRÊS PROPOSTAS de lettering (02/12, pedido do Mike; a reconstrução anterior — podre_reconstrucao_02dez — foi DESCARTADA como
direção artística e fica só como histórico). Só o ícone 128×128.
Referência principal = ROTTEN original; secundária (composição) = PODRE aprovado em 18/11.
Fundo: o da reconstrução de 02/12 (arte limpa do Mike só onde o JP tinha o kanji; px originais do JP no resto; caveira do EN) — podre_reconstrucao_02dez.fundo_limpo.
Letras construídas com PEÇAS do próprio ROTTEN (desenho, contorno irregular, desgaste interno e auréola vêm juntos):
  * P = o R do ROTTEN sem a perna; o bojo fecha com um corte DIAGONAL suave (antisserrilhado), não em degrau;
  * R = o R do ROTTEN (reduzido e inclinado conforme a proposta);
  * D = haste + topo do R (serifa, irregularidade) + bojo = metade direita do O, encaixados e inclinados como uma letra;
  * O, E = os do ROTTEN (cópia exata quando só deslocados; escala/rotação leves quando a composição pede).
  A forma da referência tipográfica do Mike (P, D, R) guiou as proporções (bojo do P na metade superior, D com bojo cheio, R com perna).
Branco de cada peça = a letra + 1 px de antisserrilhado (sem o cinza da personagem); letras reamostradas recebem contraste na borda até a nitidez
do ROTTEN (transição ≈ 0,8; rascunho _RASCUNHO_..._borda_suave: 1,0–1,5, borradas). Auréola: a do ROTTEN transplantada com a peça (plumas e
manchas), com PISO no perfil mediano do ROTTEN por direção (nunca abre furo); onde a peça estava sobre o bloco vermelho (auréola não mensurável),
perfil orgânico — entre a mediana e o p80 do ROTTEN por direção (acima/lado/abaixo), modulado por ruído suave alongado na vertical (plumas).
Nada pinta sobre a personagem (máscara dos px escuros opacos do JP, borda suave) — rascunho _RASCUNHO_..._sobre_personagem: a auréola (e, na B, o P) avançava sobre o cabelo/mão.
Propostas (posições finais após ajuste do espaçamento ao ritmo de cada uma):
  A "arco do ROTTEN": P exato no lugar do R, o pequeno encaixado sob o bojo, D/R/E descendo em arco; vãos ≈ 2,5 px.
  B "estável (18/11)": alturas próximas, O e E maiores, descida suave, pouca rotação; vãos ≈ 2,0 px; palavra até x 125 (como o ROTTEN).
  C "trêmula": letras alternando para cima/baixo e inclinações alternadas (R contra-inclinado, E bem girado), como o salto dos dois T do ROTTEN.
P8 parcial (paleta dos px não alterados do JP + vagas). Saída: candidatas/d2/records/podre_composicao_02dez/{A,B,C}/
  build/venv/bin/python podre_composicao_02dez.py"""
import json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_derivados_alfa_letras as PD  # noqa: E402
import podre_reconstrucao_02dez as RC  # noqa: E402

IF = Path(__file__).resolve().parents[1]; OUT = IF / "candidatas/d2/records/podre_composicao_02dez"; S = 4
PARAM = {
    "A": dict(P=("exato", (0, 0)), O=("exato", (-5, 0)), D=("D", (89.75, 30.0), 25.0, 8.0), R=("R", (100.94, 45.5), 0.66, 14.0), E=("E", (110.57, 52.0), 1.08, 6.0), semente=7),
    "B": dict(P=("exato", (0, 0)), O=("O", (76.39, 30.5), 1.25, 0.0), D=("D", (93.9, 30.5), 26.0, 4.0), R=("R", (108.1, 41.0), 0.76, 8.0), E=("E", (118.70, 48.5), 1.25, 10.0), semente=11),
    "C": dict(P=("P", (62.0, 25.0), 1.0, -6.0), O=("O", (76.97, 25.5), 1.0, -14.0), D=("D", (90.83, 35.0), 27.0, 16.0), R=("R", (107.48, 42.0), 0.64, -6.0), E=("E", (116.75, 53.5), 1.2, 22.0), semente=19)}
YY, XX = np.mgrid[0:128, 0:128]


class Rotten:
    def __init__(self, en, fundo):
        b = fundo[..., 3] / 255; A = en[..., 3] / 255
        reg = np.zeros((128, 128), bool); reg[0:68, 52:128] = True; reg[42:68, 58:88] = False
        self.cw = (np.clip(np.minimum(en[..., 1], en[..., 2]) / 255 * A, 0, 1) * reg).astype(np.float32)
        self.h = (np.clip((A - b) / np.maximum(1 - b, 1e-3), 0, 1) * (b < 0.9) * reg).astype(np.float32)
        self.vis = b < 0.9
        W = self.cw >= 0.5; lab, n = ndi.label(W, np.ones((3, 3))); sz = ndi.sum(W, lab, range(1, n + 1))
        comps = sorted([i + 1 for i in range(n) if sz[i] >= 25], key=lambda i: np.where(lab == i)[1].min())
        self.id = dict(zip(["R", "O", "T1", "T2", "E", "N"], comps)); self.lab = lab
        _, ind = ndi.distance_transform_edt(lab == 0, return_indices=True); self.cel = lab[ind[0], ind[1]]
        self.D, self.tab = self._perfis()

    def _perfis(self):
        Wm = self.cw >= 0.5; d, ind = ndi.distance_transform_edt(~Wm, return_indices=True); ang = np.arctan2(-(YY - ind[0]), XX - ind[1])
        ok = self.vis & ~Wm & (d > 0) & (YY < 68) & (XX >= 52); D = np.arange(0, 9); tab = {}
        for nome, sel in (("acima", np.sin(ang) > 0.7), ("abaixo", np.sin(ang) < -0.7), ("lado", np.abs(np.cos(ang)) > 0.7)):
            med, p80 = [1.0], [1.0]
            for dd in D[1:]:
                s = ok & sel & (d > dd - 0.5) & (d <= dd + 0.5)
                med.append(float(np.median(self.h[s])) if s.sum() > 4 else 0.0); p80.append(float(np.percentile(self.h[s], 80)) if s.sum() > 4 else 0.0)
            tab[nome] = (np.minimum.accumulate(med), np.minimum.accumulate(p80))
        return D.astype(float), tab

    def peca(self, nome, corte=None, keep=None):
        lid = self.id[nome]; m = self.cel == lid; letra = self.lab == lid
        if keep is not None:
            base = letra & (keep > 0.5)
        else:
            base = letra & ~corte if corte is not None else letra
        dl = ndi.distance_transform_edt(~base); zona = m & (dl <= 7)
        if corte is not None or keep is not None:
            fora = letra & ~base; dc = ndi.distance_transform_edt(~fora) if fora.any() else np.full((128, 128), 99.0); zona &= (dl < dc) | (dl <= 0.5)
        c = np.where(zona & (dl <= 1.0), self.cw * (keep if keep is not None else 1), 0)
        if corte is not None:
            c = np.where(corte & letra, 0, c)
        return c.astype(np.float32), np.where(zona, self.h, 0).astype(np.float32), (zona & self.vis)

    def pecas(self):
        x1, y1, x2, y2 = 70.0, 21.5, 60.0, 28.5; nx, ny = (y2 - y1), -(x2 - x1); nn = np.hypot(nx, ny); nx, ny = nx / nn, ny / nn
        sd = (XX - x1) * nx + (YY - y1) * ny
        if (65 - x1) * nx + (32 - y1) * ny < 0:
            sd = -sd
        keep = np.clip(0.5 - sd, 0, 1); keep = np.where((YY >= 27) & (XX >= 60), 0, keep); keep = np.where((YY < 21) | (XX < 60), 1, keep)
        R = self.lab == self.id["R"]; O = self.lab == self.id["O"]
        return dict(P=self.peca("R", keep=keep.astype(np.float32)), R=self.peca("R"), O=self.peca("O"), E=self.peca("E"),
                    Dh=self.peca("R", corte=((XX >= 61) | ((YY >= 25) & (XX >= 60))) & R), Ob=self.peca("O", corte=(XX < 75) & O))


up = lambda m: cv2.resize(m.astype(np.float32), (128 * S, 128 * S), interpolation=cv2.INTER_CUBIC).clip(0, 1)
reduz = lambda Z: Z.reshape(128, S, 128, S).mean((1, 3))


def centro(c):
    m = c >= 0.5; ys, xs = np.where(m); return (xs.min() + xs.max() + 1) / 2, (ys.min() + ys.max() + 1) / 2


def warp(Zs, src, dst, esc=(1.0, 1.0), ang=0.0):
    sx, sy = esc; a = np.radians(ang); Rm = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]) @ np.diag([sx, sy])
    t = np.array(dst) * S - Rm @ (np.array(src) * S); M = np.hstack([Rm, t[:, None]]).astype(np.float32)
    return [cv2.warpAffine(Z, M, (128 * S, 128 * S), flags=cv2.INTER_LINEAR, borderValue=0) for Z in Zs]


def transforma(p, dst, esc=1.0, ang=0.0):
    return warp([up(p[0]), up(p[1]), up(p[2].astype(np.float32))], centro(p[0]), dst, (esc, esc), ang)


def exato(p, dx=0, dy=0):
    return [np.kron(np.roll(np.roll(z.astype(np.float32), dy, 0), dx, 1), np.ones((S, S), np.float32)) for z in p]


def letra_D(pc, dst, altura, ang):
    s_h = altura / 33.0; s_o = altura / 18.5
    A = warp([up(z.astype(np.float32)) for z in pc["Dh"]], centro(pc["Dh"][0]), (64 - 7 * s_h / 2, 64), (s_h, s_h))
    B = warp([up(z.astype(np.float32)) for z in pc["Ob"]], centro(pc["Ob"][0]), (64 + 4.6 * s_o * 0.55, 64.5), (s_o * 0.92, s_o))
    U = [np.maximum(a, b) for a, b in zip(A, B)]
    return warp(U, centro(reduz(U[0])), dst, (1.0, 1.0), ang)


def monta(pc, prm):
    it = []
    for k in "PODRE":
        p = prm[k]
        if p[0] == "exato":
            it.append(exato(pc[k], *p[1]))
        elif p[0] == "D":
            it.append(letra_D(pc, p[1], p[2], p[3]))
        else:
            it.append(transforma(pc[p[0]], p[1], p[2], p[3]))
    return it


def aureola(rt, U, semente):
    dist, ind = ndi.distance_transform_edt(U < 0.5, return_indices=True); dist = dist / S
    Y, Xg = np.mgrid[0:U.shape[0], 0:U.shape[1]]; ang = np.arctan2(-(Y - ind[0]), Xg - ind[1])
    wu = np.clip(np.sin(ang), 0, 1) ** 2; wd = np.clip(-np.sin(ang), 0, 1) ** 2; wl = np.cos(ang) ** 2; ws = wu + wd + wl + 1e-6
    n = np.random.default_rng(semente).random((128, 128)).astype(np.float32); n = ndi.gaussian_filter(n, (2.2, 0.9)); n = up((n - n.min()) / (n.max() - n.min() + 1e-6))
    pf = lambda nome, q: np.interp(dist, rt.D, rt.tab[nome][q])
    med = (wu * pf("acima", 0) + wd * pf("abaixo", 0) + wl * pf("lado", 0)) / ws; p80 = (wu * pf("acima", 1) + wd * pf("abaixo", 1) + wl * pf("lado", 1)) / ws
    alcance = (U < 0.5) & (dist <= 7.5)                       # o perfil termina em 7,5 px (sem névoa no resto da imagem — rascunho _RASCUNHO_..._nevoa)
    return med * alcance, np.clip(med + (p80 - med) * np.clip(n * 1.6 - 0.2, 0, 1.4), 0, 1) * alcance, dist


def transicao(c):
    W = c >= 0.5; per = (W & ~ndi.binary_erosion(W)).sum(); return float(((c > 0.15) & (c < 0.85)).sum() / max(per, 1))


def nitidez(c, alvo=0.8):
    """letra reamostrada (transição branco→vermelho > 0,9 px por px de contorno; ROTTEN 0,36–0,99) → contraste da cobertura até ~0,8"""
    if transicao(c) <= 0.9:
        return c, 1.0
    for k in np.arange(1.1, 4.01, 0.1):
        ck = np.clip((c - 0.5) * k + 0.5, 0, 1) * (c > 0.02)
        if transicao(ck) <= alvo:
            return ck, round(float(k), 1)
    return ck, round(float(k), 1)


def compor(rt, itens, fundo, semente, pers):
    U = np.maximum.reduce([i[0] for i in itens]); piso, sint, dist = aureola(rt, U, semente)
    Ht = np.maximum.reduce([i[1] for i in itens]); Kt = np.clip(np.maximum.reduce([i[2] for i in itens]), 0, 1)
    H = np.where(U >= 0.5, 1.0, np.maximum.reduce([Kt * Ht * (dist <= 6.0), (1 - Kt) * sint, piso]))
    livre = 1 - np.clip(ndi.gaussian_filter(pers.astype(np.float32), 0.6) * 1.5, 0, 1) * 1.0                # personagem intacta: nada pinta sobre ela
    livre = np.where(pers, 0, livre)
    cs = [nitidez(reduz(i[0]))[0] for i in itens]                                            # borda nítida como a do ROTTEN
    h = reduz(H) * livre; c = np.maximum.reduce(cs) * livre; red = np.array([244., 0, 0])
    pm = lambda a: np.concatenate([a[..., :3] * a[..., 3:] / 255, a[..., 3:]], -1)
    x = np.concatenate([red * h[..., None], h[..., None] * 255], -1) + pm(fundo.astype(float)) * (1 - h[..., None])
    x = np.concatenate([np.full(3, 255.) * c[..., None], c[..., None] * 255], -1) + x * (1 - c[..., None])
    iso = np.concatenate([np.full(3, 255.) * c[..., None], c[..., None] * 255], -1) + np.concatenate([red * h[..., None], h[..., None] * 255], -1) * (1 - c[..., None])
    return RC.de_pm(x), RC.de_pm(iso), cs


def revisao(o, letras, jp, info):
    mm = [l >= 0.5 for l in letras]; ordem = "PODRE"; gap = lambda a, b: float(ndi.distance_transform_edt(~a)[b].min())
    cf = {}
    for k, m in zip(ordem, mm):
        f = ndi.binary_fill_holes(m) & ~m; fl, fk = ndi.label(f); cf[k] = sorted(int(s) for s in ndi.sum(f, fl, range(1, fk + 1)) if s >= 2)
    U = np.maximum.reduce(mm); perto = ndi.binary_dilation(U, iterations=7)
    vis = lambda x: np.where(x[..., 3:] == 0, 0, x.astype(int)); jp8 = jp.astype(np.uint8)
    fora = ~info["area_substituida"] & ~info["caveira"] & ~perto
    branco_jp = (jp[..., :3].min(-1) > 200) & (jp[..., 3] > 200)
    resid = branco_jp & info["area_substituida"] & ~perto & ~info["caveira"] & (o[..., :3].min(-1) > 200) & (o[..., 3] > 200)
    escuro_isolado = (o[..., :3].max(-1) < 90) & (o[..., 3] > 60) & ndi.binary_dilation(U, iterations=2) & ~U      # furo escuro colado à letra
    return dict(vaos={f"{a}-{b}": round(gap(x, y), 2) for a, b, x, y in zip(ordem, ordem[1:], mm, mm[1:])}, contraformas=cf,
                caixas={k: [int(np.where(m)[1].min()), int(np.where(m)[1].max()), int(np.where(m)[0].min()), int(np.where(m)[0].max())] for k, m in zip(ordem, mm)},
                letras_separadas=bool(all(gap(x, y) > 0.9 for x, y in zip(mm, mm[1:]))), residuo_do_kanji_px=int(resid.sum()),
                furos_escuros_colados_a_letra_px=int(escuro_isolado.sum()),
                fora_da_area_trabalhada_identico_ao_JP=bool((vis(o)[fora] == vis(jp8)[fora]).all()), personagem_intacta=bool((vis(o)[info["personagem"]] == vis(jp8)[info["personagem"]]).all()))


def main():
    OUT.mkdir(exist_ok=False)
    jp = RC.ler(RC.B / "jp/image_ornament__ORN149.gim.png"); en = RC.ler(RC.B / "en/image_ornament__ORN149.gim.png")
    fundo, info = RC.fundo_limpo(jp, en); rt = Rotten(en, fundo.astype(np.float32)); pc = rt.pecas(); res = {}
    jp8 = jp.astype(np.uint8)
    for k, prm in PARAM.items():
        bruto, iso, letras = compor(rt, monta(pc, prm), fundo, prm["semente"], info["personagem"])
        mud = (bruto != jp8).any(-1); fixas = np.unique(jp8[~mud].reshape(-1, 4), axis=0); q, err, _ = PD.paleta_gulosa(fixas, bruto[mud], 256 - len(fixas))
        o = jp8.copy(); o[mud] = q; o[o[..., 3] == 0] = (255, 255, 255, 0)
        d = OUT / k; d.mkdir()
        for nome, im in ((f"ORN149_ornament_proposta_{k}.png", o), (f"lettering_isolado_{k}.png", iso)):
            p = d / nome; Image.fromarray(im, "RGBA").save(p); p.chmod(0o444)
        res[k] = dict(parametros={l: prm[l] for l in "PODRE"}, px_alterados_vs_JP=int(mud.sum()), erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
                      cores=int(len(np.unique(o.reshape(-1, 4), axis=0))), revisao=revisao(o, letras, jp, info))
    res["perfis_aureola_ROTTEN"] = {k: dict(mediana=np.round(v[0][:6], 2).tolist(), p80=np.round(v[1][:6], 2).tolist()) for k, v in rt.tab.items()}
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    for k in "ABC":
        print(k, json.dumps(res[k]["revisao"], ensure_ascii=False), res[k]["cores"], res[k]["erro_p8"])


if __name__ == "__main__":
    main()
