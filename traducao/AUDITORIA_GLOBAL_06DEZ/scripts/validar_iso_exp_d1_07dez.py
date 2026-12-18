#!/usr/bin/env python3
"""Valida a ISO experimental do D1 (07/12/2026, noite) contra a ISO de ENTREGA do D1 (intocada). Só leitura.

1) todos os arquivos da ISO (sha256 de cada um, nova × entrega);
2) RES.DAT e first.dat folha a folha (gz descomprimido). Toda folha diferente é classificada:
   - OBJ_M7_CONHECIDO: OBJ das 4 cenas que já diferiam da entrega (BKIR_0107A, CKUR_0178A, EMAN_0015A, EMAN_0041A; registro
     RESULTADO_E2B_OFICIAL.json obj_d1) — qualquer outro OBJ = OBJ_INESPERADO;
   - GIM_E5_OK / GIM_E5_FALHA: textura do lote E5 do D1 — a nova = PNG da candidata; alfa e RGB visível = PNG aprovado do 22NOV_ap
     (só texels alfa 0 mudam);
   - GIM_MANIFESTO_APROVADO: textura de linha aprovada do 22NOV_ap que a entrega ainda não tinha (a nova = PNG aprovado);
   - GIM_INESPERADO / OUTRA_INESPERADA: o resto (tem de ser explicado).
Uso: validar_iso_exp_d1_07dez.py NOVA.iso ENTREGA.iso SAIDA_DIR MANIFESTO_EXP_D1.tsv MANIFESTO_22NOV_ap.tsv"""
import csv, hashlib, json, re, sys
from pathlib import Path
import numpy as np
from PIL import Image
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas")); sys.path.insert(0, str(ROOT / "traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3"))
import isofs  # noqa
import sobrepor_manifesto as A3  # noqa
NOVA, REF, OUT, MAN_EXP, MAN_AP = map(Path, sys.argv[1:6])
M7 = {"BKIR_0107A", "CKUR_0178A", "EMAN_0015A", "EMAN_0041A"}


def chaves(rec):
    return [c.strip() for c in re.split(r"\s+[/+]\s+", rec)]


def ler_man(p, filtro):
    out = {}
    for r in csv.DictReader(open(p, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE):
        if r["disco"] != "1" or not filtro(r):
            continue
        for k in chaves(r["recurso"]):
            out.setdefault(k.split("/")[-1], []).append((k, r["caminho_completo"], r["aprovacao_visual"][:60]))
    return out


cand = ler_man(MAN_EXP, lambda r: "EXPERIMENTAL E5" in r["aprovacao_visual"])
aprov = ler_man(MAN_AP, lambda r: True)
res = {"nova": str(NOVA), "ref": str(REF), "candidatas_E5_chaves": len(cand), "chaves_22NOV_ap_D1": len(aprov)}
# 1) todos os arquivos
en, er = {e.path: e for e in isofs.entries(str(NOVA))}, {e.path: e for e in isofs.entries(str(REF))}
res["arquivos"] = {}
for a in sorted(set(en) | set(er)):
    if a not in en or a not in er:
        res["arquivos"][a] = "SÓ EM UMA"; continue
    try:
        n, r = isofs.read_file(str(NOVA), a), isofs.read_file(str(REF), a)
    except Exception as ex:  # noqa
        continue                                    # diretório
    if n != r:
        res["arquivos"][a] = f"DIFERENTE ({len(r)} → {len(n)} bytes)"
res["arquivos_iguais"] = sum(1 for a in set(en) & set(er)) - len(res["arquivos"])
linhas, cont = [], {}


def reg(a, p, cl, det=""):
    linhas.append([a, p, cl, det]); cont[cl] = cont.get(cl, 0) + 1


for a in ("/PSP_GAME/INSDIR/RES.DAT", "/PSP_GAME/USRDIR/first.dat"):
    n, r = isofs.read_file(str(NOVA), a), isofs.read_file(str(REF), a)
    fn, fr = A3.folhas(n), A3.folhas(r)
    for p in sorted(set(fn) ^ set(fr)):
        reg(a, p, "SÓ_NA_NOVA" if p in fn else "SÓ_NA_ENTREGA")
    for p in sorted(set(fn) & set(fr)):
        bn, br = A3.bruto(fn[p]), A3.bruto(fr[p])
        if bn == br:
            continue
        nome = p.split("/")[-1]
        if nome.lower().endswith(".obj") or nome.lower().endswith(".obj.gz"):
            cena = p.split("/")[1] if p.startswith("script/") else p
            reg(a, p, "OBJ_M7_CONHECIDO" if any(m in p for m in M7) else "OBJ_INESPERADO"); continue
        if bn[:4] in (b"MIG.", b".GIM") or br[:4] in (b"MIG.", b".GIM"):
            N, R = A3.gim_rgba(bn), A3.gim_rgba(br)
            base = nome[:-3] if nome.endswith(".gz") else nome
            ks = [k for k in (nome, base) if k in cand]
            if ks:
                k, cam, _ = cand[ks[0]][0]
                C = np.array(Image.open(cam).convert("RGBA"))
                ap_ = [x for x in aprov.get(ks[0], []) if x[0] == k] or aprov.get(ks[0], [])
                AP = np.array(Image.open(ap_[0][1]).convert("RGBA")) if ap_ else None
                ref_nome = "22NOV_ap"
                if AP is None or AP.shape != N.shape:      # linha NOVA do lote (sg_new, CUT_PCUT03): referência = entrega
                    AP, ref_nome = R, "entrega"
                ok_c = N.shape == C.shape and bool(np.array_equal(N, C))
                if AP is not None and AP.shape == N.shape:
                    vis = AP[..., 3] > 0
                    ok_a = bool(np.array_equal(N[..., 3], AP[..., 3])); ok_v = bool(np.array_equal(N[vis][:, :3], AP[vis][:, :3]))
                    mud = int(((N[..., :3] != AP[..., :3]).any(-1) & ~vis).sum())
                else:
                    ok_a = ok_v = False; mud = -1
                reg(a, p, "GIM_E5_OK" if ok_c and ok_a and ok_v else "GIM_E5_FALHA",
                    f"ref={ref_nome} igual_candidata={ok_c} alfa=ref:{ok_a} visiveis=ref:{ok_v} texels_alfa0_mudados={mud} ref_entrega_mesma_versao={bool(np.array_equal(R[..., 3], N[..., 3]) and np.array_equal(R[R[..., 3] > 0][:, :3], N[R[..., 3] > 0][:, :3]))}")
                continue
            ks = [k for k in (nome, base) if k in aprov]
            if ks:
                iguais = []
                for k, cam, apv in aprov[ks[0]]:
                    if Path(cam).exists():
                        P_ = np.array(Image.open(cam).convert("RGBA"))
                        iguais.append(P_.shape == N.shape and bool(np.array_equal(P_, N)))
                reg(a, p, "GIM_MANIFESTO_APROVADO" if any(iguais) else "GIM_MANIFESTO_DIVERGE",
                    f"linhas={len(aprov[ks[0]])} nova=PNG aprovado:{any(iguais)} {aprov[ks[0]][0][2]}")
                continue
            reg(a, p, "GIM_INESPERADO", f"{R.shape}→{N.shape}")
            continue
        reg(a, p, "OUTRA_DIFERENTE", f"{len(br)}→{len(bn)} bytes")
res["folhas_diferentes"] = cont
OUT.mkdir(parents=True, exist_ok=True)
with open(OUT / "VALIDACAO_ISO_EXP_D1.tsv", "w", encoding="utf-8") as s:
    s.write("arquivo\tfolha\tclasse\tdetalhe\n")
    for l in linhas:
        s.write("\t".join(map(str, l)) + "\n")
res["md5_nova"] = hashlib.md5(NOVA.read_bytes()).hexdigest()
res["md5_entrega"] = hashlib.md5(REF.read_bytes()).hexdigest()
(OUT / "VALIDACAO_ISO_EXP_D1.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
print(json.dumps(res, ensure_ascii=False, indent=1))
