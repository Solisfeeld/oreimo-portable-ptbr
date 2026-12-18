#!/usr/bin/env python3
"""Auditoria (01/12, pedido do Mike) — SÓ LEITURA: faixa branca / opacidade do contorno branco do texto nos balões.
D2 (aprovados do manifesto vigente + reservados): compara o alfa ATUAL dos pixels brancos da área do texto com o alfa CORRETO (ajuste do
degradê sobre a saída do tukkomi sem quantização P8 — faixa_branca_baloes_01dez.corrigir, sem gravar). Medidas:
  d16 = pixels brancos com |Δα| ≥ 16;  degrau = colunas em que, sob o texto, o alfa atual cai ≥ 24 de uma linha para a seguinte (branco
  opaco → miolo) e o correto não cai (≤ 12);  sobe/desce = pixels em que o atual está ≥ 16 acima/abaixo do correto.
  Defeito comprovado: d16 ≥ 40 E degrau ≥ 5 (calibrado no CKUR_0016TB v1: ver saída). Abaixo disso = contorno natural / diferença desprezível.
D1: o PNG aprovado é a saída direta do tukkomi (sem o ajuste do degradê do D2); a quantização acontece na codificação P8 do GIM (construtor/A3).
  Mede-se o ciclo PNG → GIM P8 (formato da textura JP) → PNG: d16 e degrau nos pixels brancos, como no jogo.
Saída: IF/auditoria_faixa_branca_01dez/{d2.tsv,d1.tsv,resumo.json} (recusa sobrescrever). Uso: build/venv/bin/python auditar_faixa_branca_01dez.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3")
import faixa_branca_baloes_01dez as K  # noqa: E402
import sobrepor_manifesto as S  # noqa: E402
IF = K.IF; OUT = IF / "auditoria_faixa_branca_01dez"


def medir(atual, certo, zona):
    d = atual - certo
    d16 = int((zona & (np.abs(d) >= 16)).sum())
    queda_a = np.zeros_like(zona); queda_c = np.zeros_like(zona)
    queda_a[:-1] = (atual[:-1] - atual[1:] >= 24) & zona[:-1]; queda_c[:-1] = (certo[:-1] - certo[1:] <= 12)
    degrau = int((queda_a & queda_c).any(0).sum())
    return dict(d16=d16, degrau_colunas=degrau, sobe=int((zona & (d >= 16)).sum()), desce=int((zona & (d <= -16)).sum()))


def d2():
    nomes = []
    for l in K.MAN.read_text(encoding="utf-8").splitlines()[1:]:
        c = l.split("\t")
        if c[0] == "2" and "image_tukkomi/" in c[3]:
            nomes.append((c[1][:-4], "aprovado (" + K.MAN.stem[-8:] + ")"))
    for p in sorted((K.RES / "final").glob("*_v1.png")):
        n = p.name[:-7]
        if not K.no_manifesto(n):
            nomes.append((n, "reservado (candidata)"))
    nomes.append(("CKUR_0016TB", "calibração: v1 de 29/11"))
    linhas = ["balão\tsituação\tbase\td16\tdegrau_colunas\tsobe\tdesce\tdefeito\tobs"]; res = {}
    for n, sit in nomes:
        try:
            if sit.startswith("calibração"):
                orig = K.base_de; K.base_de = lambda _n: K.RES / "final/CKUR_0016TB_v1.png"
                try:
                    pb, a, out, zona = K.corrigir(n)
                finally:
                    K.base_de = orig
            else:
                pb, a, out, zona = K.corrigir(n)
            m = medir(a[..., 3], out[..., 3], zona); dfe = m["d16"] >= 40 and m["degrau_colunas"] >= 5; obs = ""
        except Exception as e:                                         # noqa: BLE001
            pb, m, dfe, obs = K.base_de(n), dict(d16="", degrau_colunas="", sobe="", desce=""), "?", str(e)[:120]
        res[f"{n}|{sit}"] = dict(m, defeito=dfe, obs=obs)
        linhas.append("\t".join(map(str, [n, sit, pb, m["d16"], m["degrau_colunas"], m["sobe"], m["desce"], "SIM" if dfe is True else ("NÃO" if dfe is False else "?"), obs])))
    (OUT / "d2.tsv").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    return res


def d1():
    folhas = S.folhas((K.R / "build/extraido/disco1_jp/RES.DAT").read_bytes())
    man = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_ad.tsv"
    linhas = ["balão\tarquivo\tcores_png\td16\tdegrau_colunas\tdefeito"]; res = {}
    for l in man.read_text(encoding="utf-8").splitlines()[1:]:
        c = l.split("\t")
        if c[0] != "1" or "image_tukkomi/" not in c[3]:
            continue
        n = c[1][:-4]; p = Path(c[5]); a = np.array(Image.open(p).convert("RGBA")).astype(int)
        chave = next((k for k in (f"image_tukkomi/{n}.gim", c[3]) if k in folhas), None)
        if chave is None:
            linhas.append(f"{n}\t{p}\t\t\t\tsem textura JP"); continue
        g, _ = S.encode_to_gim(p.read_bytes(), S.peek_format(S.bruto(folhas[chave]))); q = S.gim_rgba(g).astype(int)
        zona = (a[..., :3].min(-1) >= 245) & (a[..., 3] >= 100)
        m = medir(q[..., 3], a[..., 3], zona); cores = len(np.unique(a.reshape(-1, 4), axis=0))
        dfe = m["d16"] >= 40 and m["degrau_colunas"] >= 5; res[n] = dict(m, cores=cores, defeito=dfe)
        linhas.append("\t".join(map(str, [n, p, cores, m["d16"], m["degrau_colunas"], "SIM" if dfe else "NÃO"])))
    (OUT / "d1.tsv").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    return res


def main():
    OUT.mkdir(exist_ok=False)
    r2 = d2(); r1 = d1()
    cal = next(v for k, v in r2.items() if k.endswith("calibração: v1 de 29/11"))
    resumo = {"calibracao_CKUR_0016TB_v1": cal}
    for sit in ("aprovado", "reservado"):
        g = {k: v for k, v in r2.items() if k.split("|")[1].startswith(sit)}
        resumo[f"D2 {sit}"] = dict(baloes=len(g), defeito=sorted(k.split("|")[0] for k, v in g.items() if v["defeito"] is True),
                                   erro=sorted(k.split("|")[0] for k, v in g.items() if v["defeito"] == "?"))
    resumo["D1 aprovado (ciclo P8)"] = dict(baloes=len(r1), defeito=sorted(k for k, v in r1.items() if v["defeito"]),
                                            mais_de_256_cores=sum(v["cores"] > 256 for v in r1.values()))
    (OUT / "resumo.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=1), encoding="utf-8")
    for k, v in resumo.items():
        print(k, json.dumps(v, ensure_ascii=False)[:600])


if __name__ == "__main__":
    main()
