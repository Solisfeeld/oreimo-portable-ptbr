#!/usr/bin/env python3
"""ORN149 PODRE — revisão total do lettering, INCLUSIVE a P (pedido do Mike, 03/12, após a pré-aprovação da C). Só o ícone; nada formalizado.

Base = proposta C (podre_lettering_rodada_final_03dez/C, sha256 414c0c37…), mesma composição/efeitos/paleta (podre_lettering_rodada_final_03dez).

P REDESENHADA. A P cc4b tinha o traço mais pesado (p50 4,75, p90 7,25: cunha na base da haste), a silhueta esquerda com dois calombos,
bojo largo (21 px) e contraforma inclinada — era a última letra "herdada". Liberdade real dela: só y ≈ 11–34 px; o topo (y < 10)
encosta na fumaça do anexo 22 e o pé (y > 35) é a região do pé aprovada (ambas protegidas, byte a byte).
  1. P da referência limpa (anexo 26) adaptada: altura 32,6, itálico 8°, rotação −3°, traço 5,0 (inicial mais pesada, como o R do ROTTEN);
     posição/inclinação/altura escolhidas por busca (grade itálico 0/4/8 × rotação −6..3 × altura 31,5/32,6/33,5 × deslocamento inteiro)
     que maximiza a sobreposição com a P atual, pesando 4× a faixa de 3 px junto das zonas protegidas (continuidade do topo e do pé).
  2. Fusão por campo de distância assinado: P antiga onde a distância às regiões protegidas < 1,6 px, P nova a partir de 3,0 px,
     transição linear entre elas — topo e pé idênticos (0 px mudados na zona fixa), sem degrau.
  Resultado: haste reta, bojo regular, serifa superior, pé discreto; traço 3,71/4,91/7,06; contraforma 45,8 px²; larg. 19,5 (era 21,25).

Candidatas:
  C  controle: a matriz pré-aprovada, cópia byte a byte;
  F  a C com a P redesenhada (O, R, E cc4b corrigidas; D da referência) — mesma disposição;
  G  família unificada: P redesenhada + O, D, R, E da referência (braços do E reforçados de 1,5 para 2,0 px); D um pouco maior
     (1,05×, alt. 25) e E um pouco menor (0,96×) para variar a hierarquia; disposição da C (POD na base do P, RE descendo).
Saída: candidatas/d2/records/podre_lettering_revisao_total_03dez/{C,F,G}/   (não sobrescreve nada)
  build/venv/bin/python podre_lettering_revisao_total_03dez.py"""
import hashlib, json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_lettering_rodada_final_03dez as RF  # noqa: E402

K, REC, A22 = RF.K, RF.REC, RF.A22
DC = REC / "podre_lettering_rodada_final_03dez"; BASE_C = DC / "C/ORN149_ornament_C.png"
SHA_C = "414c0c37504ac11b95e79a808cd73e3a17fe3f853fc9e25735f2c6a13460a960"
OUT = REC / "podre_lettering_revisao_total_03dez"
P_AJUSTE = dict(altura=32.6, italico=8, rotacao=-3, traco=5.0, dy_8x=16, dx_8x=-12)   # resultado da busca (ver docstring)
FIXO, RAMPA = 1.6, 1.4
E_BRACO = dict(piso_px=2.2, acrescimo_px=0.2)
SPEC = {"F": RF.SPEC["C"],
        "G": dict(O=dict(base=41.0), D=dict(s=1.05, base=43.0), R=dict(s=0.98, base=56.5), E=dict(s=0.96, base=63.5))}
DESCR = {"C": "controle — matriz pré-aprovada (C), intacta", "F": "C com a P redesenhada",
         "G": "família unificada: P redesenhada + O D R E da referência, hierarquia revista"}


def sdf(M):
    return ndi.distance_transform_edt(M) - ndi.distance_transform_edt(~M)


def p_redesenhada(P0, R16P, RS):
    prot = np.kron(RS.regF22 | RS.regPe | RS.J | RS.Cc, np.ones((K, K), bool)); d = ndi.distance_transform_edt(~prot) / K
    cy, cx = ndi.center_of_mass(P0); a = P_AJUSTE
    Rp = RF.adapta(R16P, a["altura"], a["italico"], a["rotacao"], a["traco"], (cy / K, cx / K))
    Rp = np.roll(np.roll(Rp, a["dy_8x"], 0), a["dx_8x"], 1)
    Rp = ndi.gaussian_filter(Rp.astype(np.float32), 1.0) >= 0.5
    w = np.clip((d - FIXO) / RAMPA, 0, 1)
    Pn = ((1 - w) * sdf(P0) + w * sdf(Rp)) > 0
    assert not (Pn != P0)[d < FIXO].any()
    return Pn, int((Pn != P0).sum())


def main():
    assert hashlib.sha256(BASE_C.read_bytes()).hexdigest() == SHA_C
    base = RF.ld(RF.BASE); z25, z23 = np.load(RF.L25), np.load(RF.L23)
    LA = {k: z25[f"novo_{k}"] for k in "PODRE"}; LC0 = {k: z23[f"antes_{k}"] for k in "PODRE"}; LO = RF.redesenho(LC0)
    LCc = dict(np.load(DC / "C/letras_8x.npz")); RS = RF.Restricoes(); R16 = RF.letras_referencia()
    LREF = {k: RF.adapta(R16[k], *RF.REF_PARAM[k], RF.centro8(LO[k]) / K) for k in "ODRE"}
    E_ref = RF.bracos(LREF["E"], E_BRACO["piso_px"], E_BRACO["acrescimo_px"])
    Pn, mud = p_redesenhada(LCc["P"], R16["P"], RS)
    CONJ = {"F": dict(LO, D=LREF["D"]), "G": dict(LO, O=LREF["O"], D=LREF["D"], R=LREF["R"], E=E_ref)}
    OUT.mkdir(exist_ok=False); oC = RF.ld(BASE_C)
    Y, Xg = np.mgrid[0:128, 0:128]; Yr = np.hypot(Y - RF.X.CENTRO[0], Xg - RF.X.CENTRO[1])
    verm = lambda I: (I[..., 0] > 180) & (I[..., 1] < 60) & (I[..., 3] == 255)
    geral = dict(base_C=str(BASE_C.relative_to(REC)), base_C_sha256=SHA_C, P=dict(ajuste=P_AJUSTE, zona_fixa_px=FIXO, rampa_px=RAMPA,
                 px8_mudados=mud, cc4b=RF.anatomia(LCc["P"]), redesenhada=RF.anatomia(Pn), geo_cc4b=RF.geo(LCc["P"]), geo_nova=RF.geo(Pn)),
                 E_bracos=dict(E_BRACO, antes=RF.anatomia(LREF["E"]), depois=RF.anatomia(E_ref)), candidatas={})
    np.savez_compressed(OUT / "P_8x.npz", cc4b=LCc["P"], redesenhada=Pn); (OUT / "P_8x.npz").chmod(0o444)
    for n in "CFG":
        d = OUT / n; d.mkdir()
        if n == "C":
            L = LCc; o, reg, comps, pers, cranH, pal = RF.render(LA, L, base, RS); assert (o == oC).all()
            p = d / "ORN149_ornament_C.png"; shutil.copyfile(BASE_C, p); p.chmod(0o444)
            info = {k: dict(kern=RF.par(L[RF.ANTERIOR[k]], L[k]), folgas=RS.folgas(L[k])) for k in "ODRE"}
        else:
            L, info = RF.compoe(SPEC[n], CONJ[n], Pn, RS); o, reg, comps, pers, cranH, pal = RF.render(LA, L, base, RS)
            p = d / f"ORN149_ornament_{n}.png"; RF.salva(p, o)
        altC = (o != oC).any(-1); altA = (o != base).any(-1)
        Cn = comps["novo"]; hv = Cn["h"] * (1 - Cn["cl"])
        RF.salva(d / "lettering_letras_brancas.png", RF.RC.de_pm(np.concatenate([np.full(3, 255.) * Cn["cl"][..., None], Cn["cl"][..., None] * 255], -1)))
        RF.salva(d / "contorno_fumaca.png", RF.RC.de_pm(np.concatenate([RF.FD.VERM * hv[..., None], hv[..., None] * 255], -1)))
        mp = np.zeros((128, 128, 4), np.uint8); mp[..., 3] = 255; mp[altC] = (255, 170, 0, 255); RF.salva(d / "px_alterados_vs_C.png", mp)
        mp = np.zeros((128, 128, 4), np.uint8); mp[..., 3] = 255; mp[reg] = 255; RF.salva(d / "mascara_regiao.png", mp)
        _, _, pq, _, _, _ = RF.DA.pequeno(o); RF.salva(d / "SIMULACAO_pequeno_64x48_nao_e_derivado.png", pq)
        np.savez_compressed(d / "letras_8x.npz", **L); (d / "letras_8x.npz").chmod(0o444)
        letras = np.logical_or.reduce([RF.PP.desce(m) > 0 for m in list(LA.values()) + list(L.values())])
        dist = ndi.distance_transform_edt(~letras); paleta = np.unique(o.reshape(-1, 4), axis=0); b = p.read_bytes()
        res = dict(candidata=DESCR[n], spec=SPEC.get(n, "C"), letras={k: dict(RF.geo(L[k]), **RF.anatomia(L[k]), **({} if k == "P" else dict(
                   vao_com_anterior=info[k]["kern"], folgas=info[k]["folgas"]))) for k in "PODRE"}, vaos=RF.kern(L),
                   px_alterados_vs_C=int(altC.sum()), px_alterados_vs_matriz_anexo25=int(altA.sum()),
                   alterados_a_mais_de_6px_das_letras=int((altA & (dist > 6)).sum()), fora_da_regiao_identico=bool((o[~reg] == base[~reg]).all()),
                   regioes_protegidas_intactas=dict(personagem=bool((o[pers] == base[pers]).all()), caveira=bool((o[cranH] == base[cranH]).all()),
                                                    copia_EN=bool((o[RS.Cc] == base[RS.Cc]).all()), juncao=bool((o[RS.J] == base[RS.J]).all()),
                                                    pe_do_P=bool((o[RS.regPe] == base[RS.regPe]).all()), fumaca_P_anexo22=bool((o[RS.regF22] == base[RS.regF22]).all())),
                   brilho_vermelho_forte_r36=[int((verm(base) & (Yr < 36)).sum()), int((verm(oC) & (Yr < 36)).sum()), int((verm(o) & (Yr < 36)).sum())],
                   vermelho_239=dict(matriz=int((base[..., :3] == (239, 0, 0)).all(-1).sum()), C=int((oC[..., :3] == (239, 0, 0)).all(-1).sum()),
                                     candidata=int((o[..., :3] == (239, 0, 0)).all(-1).sum())),
                   paleta=dict(pal, cores=int(len(paleta)), ate_256=bool(len(paleta) <= 256)), dimensoes=list(o.shape[:2]),
                   transparentes=int((o[..., 3] == 0).sum()), cor_transparente=[list(map(int, c)) for c in np.unique(o[o[..., 3] == 0].reshape(-1, 4), axis=0)],
                   ciclo_gim=RF.EP.BE.ciclo_gim(p), hashes=dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b)))
        (d / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); (d / "medidas.json").chmod(0o444)
        geral["candidatas"][n] = res
        print(n, json.dumps({k: res[k] for k in ("vaos", "px_alterados_vs_C", "fora_da_regiao_identico", "regioes_protegidas_intactas",
                                                  "brilho_vermelho_forte_r36", "ciclo_gim", "hashes")}, ensure_ascii=False), flush=True)
    (OUT / "medidas.json").write_text(json.dumps(geral, ensure_ascii=False, indent=1), encoding="utf-8"); (OUT / "medidas.json").chmod(0o444)


if __name__ == "__main__":
    main()
