#!/usr/bin/env python3
"""Fio branco no degradê do miolo, FORA da área do lettering (01/12, pedido do Mike) — balões do D2.
Causa: a mesma da faixa branca (quantização P8 antes do ajuste do degradê), em linhas do miolo longe do texto (ex.: CKUR_0020TB, linha 71,
junto ao anel nas duas pontas: branco α f9 entre e1 e df; no JP e0). A correção da faixa (faixa_branca_baloes_01dez) age só na área do texto.
Detecção (comparação com a saída do tukkomi SEM P8 = JP no miolo original + fundo reconstruído na área limpa; fora do lettering PT): ver fios() — mediana 2D
robusta do desvio, sementes no miolo interior liso, crescimento por conectividade (rascunhos "vizinhas" e "mediana_vertical" em PF/_HISTORICO).
Correção: α = α_ref + b (forma local do degradê de referência, continuidade com o miolo do PT); RGB = o atual.
Repete até não sobrar fio. Lettering, anel, contorno branco do texto, sombra e arte intactos.
Uso: build/venv/bin/python fundo_bordas_baloes_01dez.py --auditar          → IF/auditoria_fundo_bordas_01dez/ (só leitura)
     build/venv/bin/python fundo_bordas_baloes_01dez.py NOME [...]          → candidatas/d2/fundo_bordas_01dez/ (0444; recusa sobrescrever)
       aprovado: <NOME>_fundo_01dez.png (base = manifesto vigente); reservado: <NOME>_v3.png (base = candidata mais recente)."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import faixa_branca_baloes_01dez as K  # noqa: E402
IF = K.IF; R = K.R; OUT = IF / "candidatas/d2/fundo_bordas_01dez"; AUD = IF / "auditoria_fundo_bordas_01dez"
MAN = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_af.tsv"


def no_manifesto(nome):
    for l in MAN.read_text(encoding="utf-8").splitlines()[1:]:
        c = l.split("\t")
        if c[0] == "2" and c[1] == f"{nome}.gim":
            return Path(c[5])


def base_de(nome):
    m = no_manifesto(nome)
    if m:
        return m
    for p in (IF / f"candidatas/d2/retoque_01dez/{nome}_v3.png", K.OUT / f"{nome}_v2.png", IF / f"candidatas/d2/anel_continuo_01dez/{nome}_v2.png",
              IF / f"candidatas/contorno_baloes_30nov/d2/{nome}.png", K.RES / f"final/{nome}_v1.png"):
        if p.exists():
            return p


def saida_de(nome):
    return OUT / (f"{nome}_fundo_01dez.png" if no_manifesto(nome) else f"{nome}_v3.png")


def area_texto(nome):
    """(área do lettering PT dilatada 2 px, referência = saída do tukkomi SEM P8: igual ao JP no miolo original e o fundo reconstruído por
    limpar() onde ficava o texto JP)."""
    inter = np.array(Image.open(K.inter_de(nome)).convert("RGBA")).astype(int)
    tk = K.BR.tukkomi; limpo = np.array(tk.limpar(tk.png_jp(nome))[0]).astype(int)
    texto = ndi.binary_dilation((inter != limpo).any(-1), np.ones((3, 3), bool), iterations=2)
    return texto, inter


JANELA = (21, 41)                                                     # mediana 2D do desvio (1ª rodada 9 × 15: rascunho _RASCUNHO_janela9x15)


def _mediana(r, ign=None):
    x = r.copy()
    if ign is not None:
        x[ign] = np.nan
    return ndi.generic_filter(x, np.nanmedian, size=JANELA, mode="constant", cval=np.nan)


def fios(a, j, zonas):
    """Desvio LOCAL do alfa do miolo em relação ao JP. r = α_PT − α_JP; b = mediana 2D (9 × 15) de r, recalculada sem os pixels suspeitos
    (desvio suave do degradê, robusto a manchas de várias linhas). Sementes = |r − b| ≥ 8 no miolo interior onde o degradê do JP é liso, em
    corridas horizontais ≥ 3 px; o defeito cresce por conectividade sobre os pixels com desvio (pontas junto ao anel, manchas) e inclui trechos
    ≥ 2 px na mesma linha. Devolve (máscara, b)."""
    texto, ref = zonas; j = ref                                         # referência = saída sem P8 (o parâmetro j antigo é ignorado)
    zona = (a[..., :3].min(-1) >= 245) & (a[..., 3] >= 100) & (j[..., :3].min(-1) >= 245) & (j[..., 3] >= 100) & (j[..., 3] <= 0xf0) & ~texto
    # (α de referência ≤ f0: parte translúcida do miolo, onde o desvio se vê; no branco quase opaco — pontas de espinho — 9 níveis não aparecem)
    r = np.where(zona, (a[..., 3] - j[..., 3]).astype(float), np.nan)
    b = _mediana(r); d1 = zona & (np.abs(np.nan_to_num(r) - np.nan_to_num(b)) >= 8)
    b = _mediana(r, d1); b = np.where(np.isnan(b), 0, b)
    desvio = zona & (np.abs(np.nan_to_num(r) - b) >= 8)
    ja = j[..., 3].astype(int); suave = np.zeros(ja.shape, bool); suave[1:-1] = np.abs(ja[:-2] - 2 * ja[1:-1] + ja[2:]) <= 6
    interior = ndi.binary_erosion(zona, np.ones((3, 3), bool))
    sem = ndi.binary_opening(interior & suave & desvio, np.ones((1, 3), bool))
    m = ndi.binary_propagation(sem, structure=np.ones((3, 3), bool), mask=desvio)
    m |= ndi.binary_opening(desvio, np.ones((1, 2), bool)) & m.any(1)[:, None]
    return m, np.round(b).astype(int)


def aplicar(nome, a, j=None, zonas=None):
    j = j if j is not None else np.array(Image.open(R / f"build/imagens/disco2/jp/image_tukkomi__{nome}.gim.png").convert("RGBA")).astype(int)
    zonas = zonas if zonas is not None else area_texto(nome)
    o = a.copy(); total = np.zeros(a.shape[:2], bool)
    for _ in range(3):
        f, b = fios(o, j, zonas)
        if not f.any():
            break
        total |= f; o[f, 3] = np.clip(zonas[1][f, 3] + b[f], 0, 255)
    if total.any():                                                    # limpeza: degrau vertical que sobrou colado à área corrigida
        texto, ref = zonas; _, b = fios(o, None, zonas)
        al = o[..., 3]; deg = np.zeros(al.shape, bool)
        deg[1:-1] = ((al[1:-1] - np.maximum(al[:-2], al[2:]) >= 8) | (np.minimum(al[:-2], al[2:]) - al[1:-1] >= 8))
        ra = ref[..., 3]; degr = np.zeros(al.shape, bool)
        degr[1:-1] = ((ra[1:-1] - np.maximum(ra[:-2], ra[2:]) >= 8) | (np.minimum(ra[:-2], ra[2:]) - ra[1:-1] >= 8))
        resid = deg & ~degr & (o[..., :3].min(-1) >= 245) & (al >= 100) & ~texto & ndi.binary_dilation(total, np.ones((3, 3), bool))
        o[resid, 3] = np.clip(ref[resid, 3] + b[resid], 0, 255); total |= resid
    return o, total


def auditar():
    AUD.mkdir(exist_ok=False); nomes = []
    for l in MAN.read_text(encoding="utf-8").splitlines()[1:]:
        c = l.split("\t")
        if c[0] == "2" and "image_tukkomi/" in c[3]:
            nomes.append((c[1][:-4], "aprovado (22NOV_af)"))
    for p in sorted((K.RES / "final").glob("*_v1.png")):
        n = p.name[:-7]
        if not no_manifesto(n):
            nomes.append((n, "reservado (candidata)"))
    L = ["balão\tsituação\tbase\tfio_px\tlinhas\tdefeito\tobs"]; res = {}
    for n, sit in nomes:
        try:
            pb = base_de(n); a = np.array(Image.open(pb).convert("RGBA")).astype(int)
            j = np.array(Image.open(R / f"build/imagens/disco2/jp/image_tukkomi__{n}.gim.png").convert("RGBA")).astype(int)
            f = fios(a, j, area_texto(n))[0]; ys = sorted(set(np.where(f)[0].tolist())); obs = ""
        except Exception as e:                                         # noqa: BLE001
            pb, f, ys, obs = base_de(n), None, [], str(e)[:120]
        k = int(f.sum()) if f is not None else ""; dfe = (k != "" and k >= 3)
        res[f"{n}|{sit}"] = dict(fio_px=k, linhas=ys, defeito=dfe, obs=obs)
        L.append("\t".join(map(str, [n, sit, pb, k, ys, "SIM" if dfe else ("?" if obs else "NÃO"), obs])))
    (AUD / "d2.tsv").write_text("\n".join(L) + "\n", encoding="utf-8")
    resumo = {s: dict(baloes=sum(1 for k in res if k.endswith(s)), defeito=sorted(k.split("|")[0] for k, v in res.items() if k.endswith(s) and v["defeito"]),
                      erro=sorted(k.split("|")[0] for k, v in res.items() if k.endswith(s) and v["obs"])) for s in ("aprovado (22NOV_af)", "reservado (candidata)")}
    (AUD / "resumo.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=1), encoding="utf-8")
    for s, v in resumo.items():
        print(s, json.dumps(v, ensure_ascii=False))


def main():
    if sys.argv[1:] == ["--auditar"]:
        return auditar()
    OUT.mkdir(exist_ok=True)
    for nome in sys.argv[1:]:
        pb = base_de(nome); a = np.array(Image.open(pb).convert("RGBA")).astype(int)
        o, total = aplicar(nome, a)
        if len(np.unique(o.reshape(-1, 4), axis=0)) > 256:
            pal = np.unique(a.reshape(-1, 4), axis=0); z = o[total]
            o[total] = pal[(((z[:, None, :] - pal[None]) ** 2) * np.array([1, 1, 1, 2])).sum(-1).argmin(1)]
        dst = saida_de(nome); assert not dst.exists(), dst
        Image.fromarray(o.astype(np.uint8), "RGBA").save(dst); dst.chmod(0o444)
        print(nome, dict(base=str(pb), alterados_px=int((o != a).any(-1).sum()), rgb_alterado=int((o[..., :3] != a[..., :3]).any(-1).sum()),
                         cores=len(np.unique(o.reshape(-1, 4), axis=0))))


if __name__ == "__main__":
    main()
