#!/usr/bin/env python3
"""ORN149 PODRE — propostas a partir das LETRAS DA REFERÊNCIA do Mike (02/12): a imagem enviada já contém PODRE com as formas, proporções,
inclinações, pesos e acabamento desejados → base principal do lettering (as propostas com peças do ROTTEN, podre_composicao_02dez, e a reconstrução
podre_reconstrucao_02dez ficam só como histórico). Só o ícone 128×128.
Referência: referencias_mike/ORN149_ref_PODRE_captura_Mike_02dez.png (captura 350×301 de um visualizador, ampliada ×4,42, fundo #282828; não
corresponde a nenhum arquivo do projeto). Mapeamento captura → ícone: a captura do ROTTEN no MESMO visualizador
(ORN149_ref_ROTTEN_captura_Mike_02dez.png) dá a escala (4,430) contra o ícone do EN; a do PODRE foi registrada pela caveira e pelo fundo de baixo
(escala 4,418, x0 52,07, y0 −2,01 — 3,3 px de pan em relação à do ROTTEN). Cada px do ícone = média da área correspondente da captura.
Camadas por px (modelo: branco·c + (1−c)·[vermelho (244,0,0)·h + (1−h)·fundo sobre #282828], busca em grade 41×41): c = branco das letras, h = contorno
vermelho/brilho da referência. Usadas só perto das letras (≤ 7 px; sem a caveira, sem o selo "6" do visualizador), sobre o fundo de 02/12 (arte limpa
do Mike onde havia o kanji; px do JP no resto; caveira do EN). Nada pinta sobre a personagem.
Propostas: 1 = fiel (só integrada); 2 = fiel + acabamento (borda devolvida à nitidez nativa — a captura foi suavizada pelo visualizador: transição
1,03 → 0,8, como o ROTTEN — e pontos soltos removidos); 3 = a 2 com a palavra inteira em escala única 0,96 (âncora no topo do P) para o E caber
sem encostar na borda direita (na referência o E toca x 127). P8 parcial — vagas por refinamento iterativo (médias ponderadas, cores fixas intocadas; rascunho _RASCUNHO_..._paleta_gulosa: erro máx. 53, ponto escuro no miolo do D da 3) — (paleta fixa = cores dos px não alterados do JP + cores exatas da caveira do EN — rascunho _RASCUNHO_..._paleta_caveira: caveira até 8 níveis fora). Saída: candidatas/d2/records/podre_referencia_02dez/{1,2,3}/
  build/venv/bin/python podre_referencia_mike_02dez.py"""
import json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_derivados_alfa_letras as PD  # noqa: E402
import podre_reconstrucao_02dez as RC  # noqa: E402

IF = Path(__file__).resolve().parents[1]; REF = IF / "referencias_mike"; OUT = IF / "candidatas/d2/records/podre_referencia_02dez"
CAP = REF / "ORN149_ref_PODRE_captura_Mike_02dez.png"; MAPA = (4.418, 52.069, -2.012); BG = np.array([40., 40., 40.]); RED = np.array([244., 0, 0])


def captura_128(K=8):
    s, x0, y0 = MAPA; cap = np.array(Image.open(CAP).convert("RGB")).astype(np.float32)
    M = np.float32([[s / K, 0, -x0 * s + s / (2 * K) - 0.5], [0, s / K, -y0 * s + s / (2 * K) - 0.5]])
    big = cv2.warpAffine(cap, M, (128 * K, 128 * K), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_CONSTANT, borderValue=(-1, -1, -1))
    v = big.reshape(128, K, 128, K, 3); return v.clip(0, None).mean((1, 3)), (v >= 0).all(-1).mean((1, 3))


def separa(cap, fundo):
    A = fundo[..., 3:] / 255; bgc = fundo[..., :3] * A + BG * (1 - A); g = np.linspace(0, 1, 41)
    best = np.full(cap.shape[:2], 1e9); bc = np.zeros(cap.shape[:2]); bh = np.zeros(cap.shape[:2])
    for c in g:
        for h in g:
            e = ((255 * c + (1 - c) * (RED * h + (1 - h) * bgc) - cap) ** 2).sum(-1); m = e < best; best[m] = e[m]; bc[m] = c; bh[m] = h
    return bc, bh


def transicao(c):
    W = c >= 0.5; per = (W & ~ndi.binary_erosion(W)).sum(); return float(((c > 0.15) & (c < 0.85)).sum() / max(per, 1))


def nitidez(c, alvo=0.8):
    for k in np.arange(1.0, 4.01, 0.1):
        ck = np.clip((c - 0.5) * k + 0.5, 0, 1) * (c > 0.02)
        if transicao(ck) <= alvo:
            return ck, round(float(k), 1)
    return ck, round(float(k), 1)


def limpa(c, h):
    W = c >= 0.35; lab, n = ndi.label(W, np.ones((3, 3))); sz = ndi.sum(W, lab, range(1, n + 1)); c = np.where(np.isin(lab, [i + 1 for i in range(n) if sz[i] < 3]), 0, c)
    Hm = h >= 0.25; lab, n = ndi.label(Hm, np.ones((3, 3))); sz = ndi.sum(Hm, lab, range(1, n + 1)); return c, np.where(np.isin(lab, [i + 1 for i in range(n) if sz[i] < 4]), 0, h)


def escala(c, h, esc, ancora):
    M = np.float32([[esc, 0, ancora[0] * (1 - esc)], [0, esc, ancora[1] * (1 - esc)]])
    w = lambda Z: cv2.warpAffine(Z.astype(np.float32), M, (128, 128), flags=cv2.INTER_CUBIC, borderValue=0).clip(0, 1); return w(c), w(h)


def compor(fundo, c, h, pers):
    livre = np.where(pers, 0, 1 - np.clip(ndi.gaussian_filter(pers.astype(np.float32), 0.6) * 1.5, 0, 1)); c = c * livre; h = h * livre
    pm = lambda a: np.concatenate([a[..., :3] * a[..., 3:] / 255, a[..., 3:]], -1)
    x = np.concatenate([RED * h[..., None], h[..., None] * 255], -1) + pm(fundo) * (1 - h[..., None])
    x = np.concatenate([np.full(3, 255.) * c[..., None], c[..., None] * 255], -1) + x * (1 - c[..., None])
    hv = h * (1 - fundo[..., 3] / 255)                     # isolado: só a auréola visível (vermelho sobre o bloco vermelho do fundo não aparece)
    iso = np.concatenate([np.full(3, 255.) * c[..., None], c[..., None] * 255], -1) + np.concatenate([RED * hv[..., None], hv[..., None] * 255], -1) * (1 - c[..., None])
    return RC.de_pm(x), RC.de_pm(iso)


def _pm(a): a=a.astype(float); return np.concatenate([a[...,:3]*a[...,3:]/255,a[...,3:]],-1)
def de_pm1(p):
    a=np.clip(p[:,3],0,255); rgb=np.where(a[:,None]>0,p[:,:3]*255/np.maximum(a[:,None],1e-6),255); return np.concatenate([rgb,a[:,None]],1).round().clip(0,255).astype(np.uint8)
def refina(fixas, px, vagas, it=25, semente=0):
    """fixas: cores intocáveis; px: cores novas (N×4 uint8); vagas: nº de cores livres → (q por px, erro pré-mult. máx por px)"""
    un,inv,cnt=np.unique(px,axis=0,return_inverse=True,return_counts=True); inv=inv.ravel(); P=_pm(un); F=_pm(fixas)
    # inicialização: gulosa (maior erro primeiro)
    dist=np.abs(P[:,None]-F[None]).max(-1).min(1) if len(F) else np.full(len(P),1e9); S=[]
    for _ in range(vagas):
        i=int(np.argmax(dist*np.sqrt(cnt)));
        if dist[i]<0.5: break
        S.append(P[i]); dist=np.minimum(dist,np.abs(P-P[i]).max(-1))
    S=np.array(S) if S else np.zeros((0,4))
    for _ in range(it):
        pal=np.concatenate([F,S]); d=((P[:,None]-pal[None])**2).sum(-1); a=d.argmin(1)
        for j in range(len(S)):
            m=a==len(F)+j
            if m.any(): S[j]=(P[m]*cnt[m,None]).sum(0)/cnt[m].sum()
            else:
                e=np.abs(P-pal[a]).max(-1); S[j]=P[int(np.argmax(e*np.sqrt(cnt)))]
    S8=de_pm1(S); pal8=np.concatenate([fixas,S8]); palP=_pm(pal8)
    a=((P[:,None]-palP[None])**2).sum(-1).argmin(1); e=np.abs(P-palP[a]).max(-1)
    return pal8[a][inv], e[inv]


def main():
    OUT.mkdir(exist_ok=False)
    jp = RC.ler(RC.B / "jp/image_ornament__ORN149.gim.png"); en = RC.ler(RC.B / "en/image_ornament__ORN149.gim.png")
    fundo, info = RC.fundo_limpo(jp, en); fundo = fundo.astype(np.float32); cap, cob = captura_128()
    Image.fromarray(cap.round().clip(0, 255).astype(np.uint8)).save(OUT / "referencia_captura_em_128.png")
    c0, h0 = separa(cap, fundo)
    zona = cob > 0.99; zona[:, :50] = False; zona[68:] = False; zona[0:26, 112:] = False
    W = (c0 >= 0.5) & zona; lab, n = ndi.label(W, np.ones((3, 3))); sz = ndi.sum(W, lab, range(1, n + 1)); letras = np.zeros_like(W)
    for i in range(n):
        m = lab == i + 1
        if sz[i] >= 15 and (m & info["caveira"]).sum() <= 0.5 * sz[i]:
            letras |= m
    ok = (ndi.distance_transform_edt(~letras) <= 7) & zona & ~ndi.binary_dilation(info["caveira"], iterations=1)
    c1, h1 = c0 * ok, h0 * ok
    c2, k = nitidez(c1); c2, h2 = limpa(c2, h1)
    c3, h3 = escala(c2, h2, 0.96, (52.0, 6.0))
    jp8 = jp.astype(np.uint8); res = dict(mapa_captura_icone=MAPA, transicao_referencia=round(transicao(c1), 2), contraste_acabamento=k)
    for nome, (c, h) in {"1": (c1, h1), "2": (c2, h2), "3": (c3, h3)}.items():
        bruto, iso = compor(fundo, c, h, info["personagem"])
        mud = (bruto != jp8).any(-1); cav = info["caveira"] & mud                                  # caveira do EN: cores exatas na paleta fixa
        fixas = np.unique(np.concatenate([jp8[~mud].reshape(-1, 4), bruto[cav].reshape(-1, 4)]), axis=0)
        resto = mud & ~cav; q, err = refina(fixas, bruto[resto], 256 - len(fixas))
        o = jp8.copy(); o[cav] = bruto[cav]; o[resto] = q; o[o[..., 3] == 0] = (255, 255, 255, 0); d = OUT / nome; d.mkdir()
        for arq, im in ((f"ORN149_ornament_ref_{nome}.png", o), (f"lettering_isolado_{nome}.png", iso)):
            p = d / arq; Image.fromarray(im, "RGBA").save(p); p.chmod(0o444)
        Wl = (c >= 0.5); lab2, n2 = ndi.label(Wl, np.ones((3, 3))); sz2 = ndi.sum(Wl, lab2, range(1, n2 + 1))
        comps = sorted([i + 1 for i in range(n2) if sz2[i] >= 15], key=lambda i: np.where(lab2 == i)[1].min()); cf = {}
        for nm, i in zip("PODRE", comps):
            m = lab2 == i; f = ndi.binary_fill_holes(m) & ~m; fl, fk = ndi.label(f); cf[nm] = sorted(int(s) for s in ndi.sum(f, fl, range(1, fk + 1)) if s >= 2)
        vis = lambda x: np.where(x[..., 3:] == 0, 0, x.astype(int))
        res[nome] = dict(letras=len(comps), contraformas=cf, x_palavra=[int(np.where(Wl.any(0))[0].min()), int(np.where(Wl.any(0))[0].max())],
                         personagem_intacta=bool((vis(o)[info["personagem"]] == vis(jp8)[info["personagem"]]).all()),
                         caveira_intacta=bool((o[info["caveira"]] == RC.fundo_limpo(jp, en)[0][info["caveira"]]).all()),
                         px_alterados_vs_JP=int(mud.sum()), erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
                         cores=int(len(np.unique(o.reshape(-1, 4), axis=0))))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
