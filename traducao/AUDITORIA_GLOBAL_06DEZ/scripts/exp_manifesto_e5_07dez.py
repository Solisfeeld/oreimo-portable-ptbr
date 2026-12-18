#!/usr/bin/env python3
"""Monta o MANIFESTO EXPERIMENTAL do D2 (07/12/2026) = 22NOV_ap (protegido, só lido) + lote E5 de transparências.
Para cada textura D2 com ação CORRIGIR em E5_TRANSPARENCIAS_07DEZ/ACOES_E5.tsv (exceto ORN118 LOVE — decisão do Mike — e ORN149 A27m4 —
protegido): troca o PNG da linha do manifesto pela candidata recomendada; sem linha no manifesto (sg_new, CUT_PCUT03) → linha nova.
Conferência por linha: a candidata tem o MESMO alfa e os MESMOS RGB visíveis do PNG aprovado (ou da textura vigente da ISO 22NOV_ap,
para as linhas novas); só mudam texels com alfa 0. Grava MANIFESTO_EXP_E5_07DEZ.tsv, CONFERENCIA_LINHAS.tsv e o sha256."""
import csv, hashlib, io, sys
from pathlib import Path
import numpy as np
from PIL import Image
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas")); sys.path.insert(0, str(Path(__file__).resolve().parent))
from imagens import percorrer  # noqa
from e5_transparencias_07dez import rgba, sangramento, metricas, verificar_a3  # noqa
import json, re
CLS = {(r['disco'], r['caminho']): r for r in json.loads((ROOT / 'traducao/AUDITORIA_GLOBAL_06DEZ/E5_TRANSPARENCIAS_07DEZ/CLASSIFICACAO_E5.json').read_text())}
DISCO = sys.argv[1] if len(sys.argv) > 1 else "2"   # uso: exp_manifesto_e5_07dez.py [2|1]
AG = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ"; E5 = AG / "E5_TRANSPARENCIAS_07DEZ"
OUT = AG / ("ISO_EXP_D2_07DEZ" if DISCO == "2" else "CANDIDATAS_D1_07DEZ"); OUT.mkdir(exist_ok=True)
MAN = ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_ap.tsv"
assert hashlib.sha256(MAN.read_bytes()).hexdigest().startswith("293772fa")
EXCLUIR = ("image_main/ORN118.gim", "image_ornament/ORN118.gim", "image_cutin/CUT_ORN149.gim")
RESD2 = ROOT / ("build/trabalho_07dez/RES_d2_isoap.DAT" if DISCO == "2" else "build/trabalho_07dez/RES_d1_ent.DAT")
cab, *rows = list(csv.reader(open(MAN, encoding="utf-8"), delimiter="\t"))
H = {c: i for i, c in enumerate(cab)}
acoes = [l.split("\t") for l in (E5 / "ACOES_E5.tsv").read_text().splitlines()[1:]]
alvo = [(a[1], a[6]) for a in acoes if a[0] == DISCO and a[8].startswith("CORRIGIR") and a[1] not in EXCLUIR]
vig = {}
for k, g in percorrer(RESD2.read_bytes()):
    vig.setdefault(k, g)


def chaves(rec):
    import re
    return [c.strip() for c in re.split(r"\s+[/+]\s+", rec)]


sys.path.insert(0, str(ROOT / "traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3"))
import sobrepor_manifesto as A3  # noqa  (só leitura das regras de pendência)


def pendente(r):
    return ((DISCO, r[H["recurso"]]) in A3.PENDENTES_LISTA or
            bool(A3.TEXTO_PENDENTE.search(r[H["aprovacao_visual"]].split("(registro:")[0])))


fora = []
conf = [["caminho", "linha_manifesto", "recurso", "candidata", "ref", "alfa_igual", "visiveis_iguais", "texels_alfa0_mudados", "sha256_png"]]
novas = []
for cam, rec in alvo:
    png = E5 / "candidatas" / f"D{DISCO}__{cam.replace('/', '__')}__CANDIDATA_{rec}.png"
    C = np.array(Image.open(png).convert("RGBA")); b = png.read_bytes()
    base = cam.split("/")[-1]
    idx = [i for i, r in enumerate(rows) if r[H["disco"]] in (DISCO, "1 e 2") and (cam in chaves(r[H["recurso"]]) or base in chaves(r[H["recurso"]]))]
    assert len(idx) <= 1, (cam, idx)
    if idx and pendente(rows[idx[0]]):
        fora.append((cam, idx[0] + 2, rows[idx[0]][H["recurso"]])); continue
    if idx:
        r = rows[idx[0]]; ref = Path(r[H["caminho_completo"]]); A = np.array(Image.open(ref).convert("RGBA")); refn = f"PNG aprovado ({ref.name})"
    else:
        A = rgba(vig[cam]); refn = "textura vigente da ISO 22NOV_ap"
    ai = bool(np.array_equal(A[..., 3], C[..., 3])); vis = A[..., 3] > 0
    if not (ai and np.array_equal(A[vis][:, :3], C[vis][:, :3])) and DISCO == "1" and idx:
        # D1: o PNG do manifesto é mais novo que a entrega → refaz a MESMA correção recomendada sobre o PNG do manifesto
        C = sangramento(A)[0] if rec == "B" else None
        if C is None:  # B impossível sobre o PNG do manifesto (paleta cheia) → A (cor do JP)
            rec = "A"
            cor = tuple(int(v) for v in re.search(r"→ (\d+),(\d+),(\d+)", CLS[(DISCO, cam)]["candA"]["desc"]).groups())
            C = A.copy(); C[A[..., 3] == 0, :3] = cor
        pb, _, ok_vis, ok_a3 = verificar_a3(C, A)
        assert ok_vis and ok_a3, cam
        d = OUT / "candidatas_sobre_manifesto"; d.mkdir(exist_ok=True)
        png = d / f"D1__{cam.replace('/', '__')}__CANDIDATA_{rec}_sobre_manifesto.png"; png.write_bytes(pb); b = pb
        ai = True
    vi = bool(np.array_equal(A[vis][:, :3], C[vis][:, :3]))
    mud = int(((A[..., :3] != C[..., :3]).any(-1) & ~vis).sum())
    assert ai and vi, (cam, ai, vi)
    rel = png.relative_to(AG).as_posix()
    nota = f"EXPERIMENTAL E5 07/12 (registro: só o RGB dos {mud} texels com alfa 0 trocado, candidata {rec}; ISO descartável autorizada pelo Mike em 07/12; aprovação do lote depende do teste no jogo)"
    if idx:
        r = rows[idx[0]]
        antigo = r[H["aprovacao_visual"]]
        r[H["candidata_escolhida"]] = rel; r[H["caminho_completo"]] = str(png)
        r[H["md5"]] = hashlib.md5(b).hexdigest(); r[H["sha256"]] = hashlib.sha256(b).hexdigest()
        # o texto de aprovação vigente fica igual (estado igual ao 22NOV_ap); a marca experimental vai depois de "(registro:"
        r[H["aprovacao_visual"]] = antigo.split("(registro:")[0].rstrip() + " " + nota + (" · antes: " + antigo.split("(registro:", 1)[1] if "(registro:" in antigo else "")
        conf.append([cam, str(idx[0] + 2), r[H["recurso"]], rel, refn, ai, vi, mud, hashlib.sha256(b).hexdigest()])
    else:
        recurso = {"image_main/sg_new.gim": "sg_new.gim / sg_new.gim.gz", "image_main/sg_page.gim": "sg_page.gim / sg_page.gim.gz",
                   "image_title/image_title/sg_title_select.gim.gz": "sg_title_select.gim.gz"}.get(cam, base)
        n = [""] * len(cab)
        n[H["disco"]] = DISCO; n[H["recurso"]] = recurso; n[H["grupo"]] = "E5 transparências (experimental)"; n[H["original_jp"]] = cam
        n[H["candidata_escolhida"]] = rel; n[H["caminho_completo"]] = str(png)
        n[H["md5"]] = hashlib.md5(b).hexdigest(); n[H["sha256"]] = hashlib.sha256(b).hexdigest()
        n[H["aprovacao_visual"]] = "textura vigente do construtor (imagens_texto.py) " + nota
        n[H["destino_integracao"]] = f"RES.DAT: todas as entradas '{recurso}' (global + cópias por cena), formato da textura JP"
        n[H["observacao"]] = "linha nova só do manifesto experimental"
        novas.append(n)
        conf.append([cam, "nova", recurso, rel, refn, ai, vi, mud, hashlib.sha256(b).hexdigest()])
saida = OUT / f"MANIFESTO_EXP_E5_D{DISCO}_07DEZ.tsv"
with open(saida, "w", encoding="utf-8", newline="") as s:
    w = csv.writer(s, delimiter="\t", lineterminator="\n"); w.writerow(cab); w.writerows(rows + novas)
with open(OUT / "CONFERENCIA_LINHAS.tsv", "w", encoding="utf-8") as s:
    for c in conf:
        s.write("\t".join(map(str, c)) + "\n")
sh = hashlib.sha256(saida.read_bytes()).hexdigest()
(OUT / f"MANIFESTO_EXP_E5_D{DISCO}_07DEZ.sha256").write_text(sh + f"  {saida.name}\n")
for f in fora:
    print("FORA (linha pendente no 22NOV_ap; mantida a vigente):", f)
(OUT / "FORA_PENDENTES.tsv").write_text("caminho\tlinha\trecurso\n" + "".join(f"{a}\t{b}\t{c}\n" for a, b, c in fora))
print("texturas:", len(alvo) - len(fora), "linhas trocadas:", sum(1 for c in conf[1:] if c[1] != "nova"), "novas:", len(novas), "sha256", sh)
