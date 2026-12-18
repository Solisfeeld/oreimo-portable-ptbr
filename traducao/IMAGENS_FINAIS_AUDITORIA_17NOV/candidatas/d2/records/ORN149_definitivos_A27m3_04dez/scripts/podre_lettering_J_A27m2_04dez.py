#!/usr/bin/env python3
"""ORN149 PODRE — A27m2: A27m + os microajustes pintados pelo Mike no topo do D e na base do O (04/12). EXPERIMENTAL; nada formalizado.

Referência: referencias_mike/ORN149_ref_A27m_D_topo_O_base_04dez.png (sha256 cc839428…), recorte 218×199 sobre preto.
Registro: captura da A27m a 6× exatos, alinhada à grade (origem do recorte = px (66, 13) do ícone; erro quadrático médio 7 por
canal, por busca de escala 2–8 e posição). Cada px do ícone = média do bloco 6×6 correspondente.
Diferenças > 8 níveis em relação à A27m: exatamente 4 px; todo o resto da captura é idêntico:
  topo do D   (16, 93): furo de transparência no contorno vermelho logo acima do D (alfa 192; à direita 254, acima 236; premult. 182 contra
              240–243 dos vizinhos) → vermelho cheio, opaco como o vizinho da direita;
  base do O   (43, 72) 173 → 192 (o pincel cobriu 4/6 do px com 201: entra a média do bloco), (43, 73) 243 → 201, (43, 76) 14 → 107 (G):
              a ponta de baixo do O fica mais plana e acompanha o contorno até a direita.
Aplicação: os 4 px literalmente (cor da referência, opaca — a captura é sobre preto e os vizinhos são opacos), na cor mais próxima da
paleta; se o erro passar de 3 níveis e houver vaga na paleta (≤ 256), a cor exata entra. Nada mais muda (não há suavização: o
retoque já casa com os vizinhos). As máscaras 8× das letras são as da A27m (retoque de px, como os do Mike na A27m).
Saída: candidatas/d2/records/podre_lettering_J_A27m2_04dez/  (exige a pasta ausente; OREIMO_SAIDA=<pasta> para ensaio)
  build/venv/bin/python podre_lettering_J_A27m2_04dez.py"""
import copy, hashlib, json, os, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_lettering_J_A27m_04dez as AM  # noqa: E402
AR, A, PP, RFN, RF, DV = AM.AR, AM.A, AM.PP, AM.RFN, AM.RF, AM.DV; K = AM.K; JD = AM.JD; JP_ = AM.JP_; ld = AM.ld; move = AM.move; V = AM.V
pm, snap = AM.pm, AM.snap
OUT = Path(os.environ.get("OREIMO_SAIDA", RFN.REC / "podre_lettering_J_A27m2_04dez"))
DM = RFN.REC / "podre_lettering_J_A27m_04dez/A27m"; A27M = DM / "ORN149_ornament_J_A27m.png"
SHA_A27M = "cc82f7d1d6d31eb97279015acfb794bae43ae87949ae3afa687cd2a96282abe3"
REF = RF.IF / "referencias_mike/ORN149_ref_A27m_D_topo_O_base_04dez.png"
SHA_REF = "cc83942854262ab9d6a908950928084578225072324436cd92bb7a003dfff07c"
ESC, X0, Y0 = 6, 66, 13                                         # px (X0, Y0) do ícone = canto do recorte
ESPERADOS = {(16, 93): "topo do D", (43, 72): "base do O", (43, 73): "base do O", (43, 76): "base do O"}


def referencia(oM):
    R = np.array(Image.open(REF).convert("RGB")).astype(float); H, W = R.shape[:2]; r = np.full((128, 128, 3), np.nan)
    for y in range(Y0, Y0 + H // ESC):
        for x in range(X0, X0 + W // ESC):
            r[y, x] = R[(y - Y0) * ESC:(y - Y0 + 1) * ESC, (x - X0) * ESC:(x - X0 + 1) * ESC].reshape(-1, 3).mean(0)
    d = np.nan_to_num(np.abs(r - pm(oM)[..., :3]).max(-1)); return r, d


def main():
    assert RFN.sha(A27M) == SHA_A27M and RFN.sha(REF) == SHA_REF and RFN.sha(AM.PEP) == AM.SHA_PEP
    RS = RF.Restricoes(); base = RF.ld(RF.BASE); Jm = ld(JP_); oM = ld(A27M); oP = ld(AM.PEP)
    r, d = referencia(oM); MK = sorted(tuple(p) for p in np.argwhere(d > 8).tolist())
    cob = ~np.isnan(r[..., 0]); assert set(MK) == set(ESPERADOS), MK
    assert d[cob & (d <= 8)].max() <= 3, "resto da captura deveria ser idêntico à A27m"
    o = oM.copy(); pal = np.unique(o.reshape(-1, 4), axis=0); px = []
    for y, x in MK:
        assert oM[y, x, 3] >= 190 and max(oM[y, x - 1, 3], oM[y, x + 1, 3]) >= 250        # vizinho opaco na mesma linha
        alvo = np.array([*r[y, x], 255.0]); c = snap(alvo, pal); err = float(np.abs(pm(c)[:3] - alvo[:3]).max())
        if err > 3 and len(np.unique(o.reshape(-1, 4), axis=0)) < 256:
            c = np.round(alvo).astype(np.uint8); err = 0.0
        o[y, x] = c
        px.append(dict(px=[y, x], onde=ESPERADOS[(y, x)], A27m=oM[y, x].tolist(), referencia_rgb_sobre_preto=[round(float(v), 1) for v in r[y, x]],
                       A27m2=o[y, x].tolist(), erro_paleta=round(err, 1)))
    assert len(np.unique(o.reshape(-1, 4), axis=0)) <= 256
    # medidas (as mesmas da A27m): L, reg e cr da geração da A27m
    z25 = np.load(RF.L25); LA = {k: z25[f"novo_{k}"] for k in "PODRE"}
    LJ = dict(np.load(JD / "camadas/J_letras_8x.npz")); zr = np.load(AM.DR / "O_P_8x_posicao_J.npz")
    _, _, _, _, _, pers, cranH, _ = RF.LC.fundo_e_mascaras(); cam = np.load(DV.CAMADA); Lp, op = cam["L"], cam["op"]
    LJm = dict(LJ, O=zr["O_novo"], P=zr["P_A27_peP"]); RSp = copy.copy(RS); RSp.regPe = np.zeros_like(RS.regPe)
    Lv = {k: move(m, V[0], V[1]) for k, m in LJm.items()}
    with RFN.Cena(V[2], V[3], pers, RS.Cc):
        comps, _, _ = RF.LE.com_vermelho(lambda: RF.A24.composicoes(LA, Lv))
    velho = RF.RC.de_pm(comps["antes"]["x"]); zpe = ndi.binary_dilation(RS.regPe, iterations=2) & ~pers & ~RS.Cc & ~RS.J; bp = base.copy(); bp[zpe] = velho[zpe]
    _, L, reg, cr, _ = RFN.gera(V, LA, LJm, bp, RSp, cranH, pers, Jm)
    assert all((L[k] == np.load(DM / "letras_8x.npz")[k]).all() for k in "PODRE")
    OUT.mkdir(parents=True, exist_ok=False); dd = OUT / "A27m2"; dd.mkdir()
    p = dd / "ORN149_ornament_J_A27m2.png"; RF.salva(p, o)
    m, sp, ct = RFN.medidas(o, L, V, RS, pers, cranH, cr, Jm, reg, Lp, op)
    pq, cu = dd / "SIMULACAO_pequeno_64x48_J_A27m2_nao_e_derivado.png", dd / "SIMULACAO_cutin_pegou_limpo_J_A27m2_nao_e_derivado.png"
    RF.salva(pq, sp); RF.salva(cu, ct)
    np.save(dd / "referencia_Mike_1x_rgb_sobre_preto.npy", r); (dd / "referencia_Mike_1x_rgb_sobre_preto.npy").chmod(0o444)
    mp = np.zeros((128, 128, 4), np.uint8); mp[..., 3] = 255; mp[(o != oM).any(-1)] = (255, 170, 0, 255); RF.salva(dd / "px_alterados_vs_A27m.png", mp)
    dif = (o != oM).any(-1); difP = (o != oP).any(-1); b = p.read_bytes()
    m.update(descricao="A27m2: A27m + 1 px no topo do D e 3 px na base do O, como no Paint do Mike", retoque_Mike=px,
             vs_A27m=dict(px_diferentes=int(dif.sum()), onde=np.argwhere(dif).tolist()), vs_A27_peP=dict(px_diferentes=int(difP.sum())),
             referencia=dict(arquivo=str(REF.relative_to(RF.IF)), sha256=SHA_REF, escala=ESC, origem_no_icone=[X0, Y0],
                             px_cobertos=int(cob.sum()), dif_max_fora_dos_4_px=int(d[cob & (d <= 8)].max())),
             caveira_identica_a_J_transladada=bool((o[cr] == move(Jm, V[2], V[3])[cr]).all()),
             ciclo_gim=RF.EP.BE.ciclo_gim(p), pequeno_ciclo_gim=DV.DF.ciclo_gim(pq, "image_main/ORN149.gim"),
             cutin_ciclo_gim=DV.DF.ciclo_gim(cu, "image_cutin/CUT_ORN149.gim"),
             cutin_pegou_opaco_identico_ao_CUT_J=bool((ct[op > 0] == ld(JD / "CUT_ORN149.png")[op > 0]).all()),
             hashes=dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b)))
    (dd / "medidas.json").write_text(json.dumps(m, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (dd / "medidas.json").chmod(0o444)
    (OUT / "medidas.json").write_text(json.dumps(dict(descricao=__doc__.split("\n")[0], A27m_sha256=SHA_A27M, variante=m), ensure_ascii=False, indent=1, default=float),
                                      encoding="utf-8"); (OUT / "medidas.json").chmod(0o444)
    print("A27m2", m["hashes"]["sha256"][:16], "vs A27m", m["vs_A27m"], px, "ref", m["referencia"], "def", {k: x for k, x in m["defeitos"].items() if k != "alfa_parcial_cercado_de_opacos"},
          "pal", m["paleta"], m["cor_transparente"], "cav=J", m["caveira_identica_a_J_transladada"], "cav", m["caveira"]["distancia_letras"],
          "gim", m["ciclo_gim"]["identico"], m["pequeno_ciclo_gim"]["identico"], m["cutin_ciclo_gim"]["identico"], m["cutin_pegou_opaco_identico_ao_CUT_J"], flush=True)


if __name__ == "__main__":
    main()
