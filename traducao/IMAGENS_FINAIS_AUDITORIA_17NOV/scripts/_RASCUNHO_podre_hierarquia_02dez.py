#!/usr/bin/env python3
"""ORN149 PODRE — propostas com a HIERARQUIA de tamanhos pedida pelo Mike (02/12, anexos 1–4 em referencias_mike/*_anexo_02dez.*):
  P, D e E do mesmo tamanho; O e R do mesmo tamanho, menores; composição inclinada/curva da montagem (anexo 1); estilo da referência
  (branco + auréola vermelha orgânica); P da referência (anexo 4, encaixado atrás da cabeça) SEM o escorrido; personagem, caveira e vórtice intactos.
Letras: as da referência = as da PT aprovada em 18/11 (candidatas/d2/records/ORN149_ornament.png), na resolução nativa (as capturas dos anexos
  1/2/4 são ampliações dessas mesmas letras: R IoU 0,92, E 0,77 com a mancha cinza do anexo 2). Cobertura branca por letra = min(G,B)·A.
Escorrido do P: filete sob a barriga (x 60–66, linhas 27–34) removido; linha 27 recebe o antisserrilhado da borda vizinha (x 59), como o resto da
  barriga; a auréola em volta do filete é refeita pelo perfil abaixo.
Tamanhos (altura do branco): 18/11 = P 32, O 17, D 20, R 23, E 23. Cada letra é escalada para a altura-alvo e posta na MESMA direção do arco
  de 18/11 (centro anterior → centro seguinte), à MESMA folga de 18/11 até as letras já postas (O 2,6 px, D 1,8, R 2,3, E 2,3).
  A_28: P/D/E 28, O/R 19 (P 0,88× ancorado em (53, 24): continua atrás da cabeça); E girado 8° no arco para não encostar na borda.
  B_26: P/D/E 26, O/R 18 (mesma largura total da palavra de 18/11, x 52–120).
  C_32: P/D/E 32 (P intacto), O/R 20 — estrita; o E não cabe no arco de 18/11 e precisa descer (R +12°, E +30°).
Auréola: perfil por direção medido na PT 18/11, deslocado 1 px para que a média por anel (1–5 px) seja a de 18/11 (0,93/0,87/0,55/0,28/0,17;
  sem o deslocamento ficava ~1 px mais grossa); variação orgânica como em podre_composicao_02dez; C_32 mantém a auréola nativa do P.
Acabamento: borda das letras escaladas com contraste até transição ~0,8 (como o ROTTEN); nada pinta sobre a personagem nem sobre a caveira.
P8 parcial: px alterados em relação ao JP requantizados (paleta fixa = cores dos px inalterados + cores exatas da caveira; vagas refinadas).
Saída: candidatas/d2/records/podre_hierarquia_02dez/<variante>/ (ORN149_ornament_hier_<v>.png, lettering_isolado_<v>.png) + medidas.json
  build/venv/bin/python podre_hierarquia_02dez.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_reconstrucao_02dez as RC  # noqa: E402
import podre_composicao_02dez as PC  # noqa: E402
import podre_referencia_mike_02dez as PR  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "PREPARACAO_FINAL_21NOV/ferramenta_a3"))
import sobrepor_manifesto as SM  # noqa: E402

IF = Path(__file__).resolve().parents[1]; OUT = IF / "candidatas/d2/records/podre_hierarquia_02dez"; S = PC.S; ORD = "PODRE"
YY, XX = np.mgrid[0:128, 0:128]
VARIANTES = {"A_28": dict(Hg=28, hp=19, giro={"E": 8}), "B_26": dict(Hg=26, hp=18, giro={}), "C_32": dict(Hg=32, hp=20, giro={"R": 12, "E": 30})}
ANCORA_P = (53.0, 24.0)


class Base:
    def __init__(self):
        self.jp = RC.ler(RC.B / "jp/image_ornament__ORN149.gim.png"); self.en = RC.ler(RC.B / "en/image_ornament__ORN149.gim.png")
        f, self.info = RC.fundo_limpo(self.jp, self.en); self.fundo = f.astype(np.float32)
        ap = RC.ler(IF / "candidatas/d2/records/ORN149_ornament.png"); self.ap = ap
        b = self.fundo[..., 3] / 255; A = ap[..., 3] / 255; self.vis = b < 0.9
        reg = np.zeros((128, 128), bool); reg[0:70, 48:128] = True; reg[42:68, 58:88] = False
        self.c = (np.clip(np.minimum(ap[..., 1], ap[..., 2]) / 255 * A, 0, 1) * reg).astype(np.float32)
        self.h = (np.clip((A - b) / np.maximum(1 - b, 1e-3), 0, 1) * self.vis * reg).astype(np.float32)
        W = self.c >= 0.5; lab, n = ndi.label(W, np.ones((3, 3))); sz = ndi.sum(W, lab, range(1, n + 1)); self.lab = lab
        self.id = dict(zip(ORD, sorted([i + 1 for i in range(n) if sz[i] >= 25], key=lambda i: np.where(lab == i)[1].min())))
        _, ind = ndi.distance_transform_edt(lab == 0, return_indices=True); self.cel = lab[ind[0], ind[1]]
        self.esc = (XX >= 60) & (XX <= 66) & (YY >= 27) & (YY <= 34) & (self.cel == self.id["P"])
        self.pe = {k: self.peca(k) for k in ORD}; self.h0 = {k: altura(self.pe[k][0]) for k in ORD}; self.c0 = {k: PC.centro(self.pe[k][0]) for k in ORD}
        rt = PC.Rotten.__new__(PC.Rotten); rt.cw, rt.h, rt.vis = self.c, self.h, self.vis; rt.D, rt.tab = rt._perfis()
        rt.D = np.concatenate([[0.0, 0.05], rt.D[2:] - 1.0]); self.rt = rt
        it = [PC.exato(self.pe[k]) for k in ORD]
        self.folga = {ORD[i]: folga(np.maximum.reduce([it[j][0] for j in range(i)]), it[i][0]) for i in range(1, 5)}

    def peca(self, k):
        letra = self.lab == self.id[k]; dl = ndi.distance_transform_edt(~letra); zona = (self.cel == self.id[k]) & (dl <= 7)
        c = np.where(zona & (dl <= 1.0), self.c, 0).astype(np.float32); h = np.where(zona, self.h, 0).astype(np.float32); kz = zona & self.vis
        if k == "P":
            c[self.esc] = 0; c[27, 60:67] = np.minimum(self.c[27, 60:67], self.c[27, 59])
            kz = kz & ~ndi.binary_dilation(self.esc, iterations=4)
        return c, h, kz

    def coloca(self, k, e, dst, ancora=None):
        p = self.pe[k]; return PC.warp([PC.up(p[0]), PC.up(p[1]), PC.up(p[2].astype(np.float32))], self.c0[k] if ancora is None else ancora, dst, (e, e), 0.0)

    def layout(self, Hg, hp, giro):
        esc = {k: (Hg if k in "PDE" else hp) / self.h0[k] for k in ORD}; it = {}
        if abs(esc["P"] - 1) < 1e-6:
            it["P"] = PC.exato(self.pe["P"]); cen = {"P": self.c0["P"]}
        else:
            it["P"] = self.coloca("P", esc["P"], ANCORA_P, ANCORA_P)
            cen = {"P": tuple(np.array(ANCORA_P) + (np.array(self.c0["P"]) - ANCORA_P) * esc["P"])}
        ant = "P"
        for k in "ODRE":
            d = np.array(self.c0[k]) - np.array(self.c0[ant]); d /= np.linalg.norm(d); g = np.radians(giro.get(k, 0))
            d = np.array([d[0] * np.cos(g) - d[1] * np.sin(g), d[0] * np.sin(g) + d[1] * np.cos(g)]); U = np.maximum.reduce([it[j][0] for j in it])
            for t in np.arange(2, 40, 0.25):
                dst = tuple(np.array(cen[ant]) + d * t); z = self.coloca(k, esc[k], dst)
                if folga(U, z[0]) >= self.folga[k]:
                    break
            it[k] = z; cen[k] = dst; ant = k
        return it, esc

    def compor(self, it, nativo_p):
        itens = [it[k] if (k == "P" and nativo_p) else [it[k][0], it[k][1], np.zeros_like(it[k][2])] for k in ORD]
        return PC.compor(self.rt, itens, self.fundo, 7, self.info["personagem"] | self.info["caveira"])


def altura(c):
    ys = np.where((c >= 0.5).any(1))[0]; return int(ys.max() - ys.min() + 1)


def folga(a, b):
    return float(ndi.distance_transform_edt(~(a >= 0.5))[b >= 0.5].min()) / S


def aneis(img, c, base):
    a = img.astype(float); b = base.fundo[..., 3] / 255; h = np.clip((a[..., 3] / 255 - b) / np.maximum(1 - b, 1e-3), 0, 1); W = c >= 0.5
    d = ndi.distance_transform_edt(~W); ok = base.vis & ~W & ~base.info["personagem"] & ~ndi.binary_dilation(base.info["caveira"], iterations=2)
    return [round(float(h[ok & (d > i - .5) & (d <= i + .5)].mean()), 2) for i in range(1, 6)]


def ciclo_gim(p):
    fo = SM.folhas((IF.parents[1] / "build/extraido/disco2_jp/RES.DAT").read_bytes()); chave = "image_ornament/ORN149.gim"
    g, aviso = SM.encode_to_gim(p.read_bytes(), SM.peek_format(SM.bruto(fo[chave]))); d = SM.gim_rgba(g)
    o = np.array(Image.open(p).convert("RGBA")); vis = lambda x: np.where(x[..., 3:] == 0, 0, x.astype(int))
    return dict(aviso=aviso or None, identico=bool((vis(np.asarray(d)) == vis(o)).all()))


def main():
    OUT.mkdir(exist_ok=False); base = Base(); jp8 = base.jp.astype(np.uint8); cav = base.info["caveira"]; pers = base.info["personagem"]
    res = dict(alturas_18_11={k: base.h0[k] for k in ORD}, folgas_18_11={k: round(v, 2) for k, v in base.folga.items()},
               escorrido_px_removidos=int((base.esc & (base.c > 0.02)).sum()), aneis_auréola_18_11=aneis(base.ap, base.c, base))
    for nome, v in VARIANTES.items():
        it, esc = base.layout(**v); bruto, iso, cs = base.compor(it, nativo_p=(v["Hg"] == 32))
        mud = (bruto != jp8).any(-1); mc = cav & mud
        fixas = np.unique(np.concatenate([jp8[~mud].reshape(-1, 4), bruto[mc].reshape(-1, 4)]), axis=0)
        resto = mud & ~mc; q, err = PR.refina(fixas, bruto[resto], 256 - len(fixas))
        o = jp8.copy(); o[mc] = bruto[mc]; o[resto] = q; o[o[..., 3] == 0] = (255, 255, 255, 0); d = OUT / nome; d.mkdir()
        p = d / f"ORN149_ornament_hier_{nome}.png"
        for arq, im in ((p.name, o), (f"lettering_isolado_{nome}.png", iso)):
            Image.fromarray(im, "RGBA").save(d / arq); (d / arq).chmod(0o444)
        cl = [PC.reduz(it[k][0]) for k in ORD]; W = np.maximum.reduce(cs) >= 0.5
        caixa = lambda m: [int(np.where(m.any(0))[0].min()), int(np.where(m.any(0))[0].max()), int(np.where(m.any(1))[0].min()), int(np.where(m.any(1))[0].max())]
        vis = lambda x: np.where(x[..., 3:] == 0, 0, x.astype(int))
        res[nome] = dict(escala={k: round(float(esc[k]), 3) for k in ORD}, alturas={k: altura(c) for k, c in zip(ORD, cl)},
                         caixas_x0_x1_y0_y1={k: caixa(c >= 0.5) for k, c in zip(ORD, cl)}, palavra=caixa(W),
                         folgas={ORD[i]: round(folga(np.maximum.reduce(cl[:i]) * 1.0, cl[i]) , 2) for i in range(1, 5)},
                         aneis_aureola=aneis(o, np.maximum.reduce(cs), base),
                         personagem_intacta=bool((vis(o)[pers] == vis(jp8)[pers]).all()),
                         caveira_intacta=bool((o[cav] == RC.fundo_limpo(base.jp, base.en)[0][cav]).all()),
                         cores=int(len(np.unique(o.reshape(-1, 4), axis=0))), erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
                         ciclo_gim=ciclo_gim(p))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
